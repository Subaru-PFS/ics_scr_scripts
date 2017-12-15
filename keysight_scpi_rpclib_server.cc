#include <atomic>
#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <tuple>
#include <vector>
#include <cstddef>
#include <cstdint>
#include <ctime>
#include "boost/thread.hpp"
#include "boost/thread/sync_bounded_queue.hpp"

#include "rpc/server.h"
#include "rpc/this_handler.h"

#include "signal_exception.hh"
#include "socket_exception.hh"
#include "command_line.hh"
#include "ini_parser.hh"
#include "keysight_exception.hh"
#include "keysight_scpi.hh"

namespace shared
{

// Keysight data
std::atomic<double> data[60];
boost::sync_bounded_queue<std::tuple<std::string, double> > command_queue(32);

}       // namespace shared

void
server(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    const auto port = cl.get<std::uint16_t>("--port", 55503);
    try
    {
        rpc::server srv(port);
        srv.bind("read?", [&](){
                std::vector<double> data;
                for (const auto& d: shared::data)
                    data.push_back(d.load());
                return data;
            });
        srv.bind("reset", [&](){
                shared::command_queue.nonblocking_push_back(std::make_tuple("reset", 0.0));
            });
        srv.run();
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
}

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        // System configuration
        std::unique_ptr<IniParser> system_ini(
            new IniParser(cl.get("--configuration", "system.ini").c_str()));
        const auto period = cl.get<std::time_t>("--period", 5);
        const auto device = cl.get("--device", "keysight1");
        const auto address = system_ini->get<std::string>(device, "address");
        const auto port = system_ini->get<std::string>(device, "port");
        // System configuration file is no longer needed
        system_ini.reset();
        boost::thread server_thread(server, argc, argv);
        for (;;)
        {
            try
            {
                Keysight::SCPI scpi(address, port);
                scpi.execute("CONFIGURE:TEMPERATURE TCOUPLE,J,(@101:120)");
                scpi.execute("ROUTE:SCAN (@101:120)");
                __BeginSignalExceptionTryContext1(SIGINT)
                const struct ::timespec delay = { 0, period > 0 ? 100000000 : 0 };
                const std::size_t nquanta = period > 0 ? 10 * period : 1;
                std::size_t quantum = 0;
                for (;;)
                {
                    if (quantum == 0)
                    {
                        struct ::timespec t;
                        ::clock_gettime(CLOCK_REALTIME, &t);
                        scpi.execute("TRIGGER:COUNT 1");
                        const auto data = scpi.query<std::vector<double> >("READ?");
                        for (decltype(data.size()) i = 0; i != data.size(); ++i)
                            shared::data[i].store(data[i]);
                        std::cerr << t.tv_sec << ' ' << t.tv_nsec;
                        for (const auto& d: data)
                            std::cerr << ' ' << d;
                        std::cerr << std::endl;
                    }
                    ++quantum;
                    if (quantum == nquanta)
                        quantum = 0;
                    std::tuple<std::string, double> command;
                    while (shared::command_queue.nonblocking_pull_front(command) == boost::queue_op_status::success)
                        std::cerr << "command = (" << std::get<0>(command) << ", " << std::get<1>(command) << ")" << std::endl;
                    ::nanosleep(&delay, 0);
                }
            }
            catch (const Keysight::Exception& e)
            {
                std::cerr << e.what() << std::endl;
            }
            catch (const net::exception& e)
            {
                std::cerr << e.what() << std::endl;
            }
            catch (const Signal::Interrupt& e)
            {
                std::cerr << e.what() << std::endl;
                break;
            }
            const struct ::timespec restart_delay = { period, 0 };
            ::nanosleep(&restart_delay, 0);
        }
        ::pthread_cancel(server_thread.native_handle());
        ::pthread_join(server_thread.native_handle(), 0);
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
