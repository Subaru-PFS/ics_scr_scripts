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
#include "eaton_exception.hh"
#include "eaton_epdu.hh"

namespace shared
{

// Eaton ePDU state
std::atomic<std::uint32_t> state;
boost::sync_bounded_queue<std::tuple<std::string, std::size_t> > command_queue(32);

}       // namespace shared

void
server(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    const auto port = cl.get<std::uint16_t>("--port", 55505);
    try
    {
        rpc::server srv(port);
        srv.bind("state?", [&](std::size_t outlet){
                if (outlet < 1 || 16 < outlet)
                    rpc::this_handler().respond_error("Argument out of range");
                return shared::state.load() & (1 << (outlet - 1));
            });
        srv.bind("all_state?", [&](){
                return shared::state.load();
            });
        srv.bind("state", [&](std::size_t outlet, bool state){
                if (outlet < 1 || 16 < outlet)
                    rpc::this_handler().respond_error("Argument out of range");
                shared::command_queue.nonblocking_push_back(std::make_tuple(state ? "turn_on" : "turn_off", outlet));
            });
        srv.bind("all_state", [&](std::uint32_t state){
                shared::command_queue.nonblocking_push_back(std::make_tuple("set_states", static_cast<std::size_t>(state)));
            });
        srv.bind("turn_on", [&](std::size_t outlet){
                if (outlet < 1 || 16 < outlet)
                    rpc::this_handler().respond_error("Argument out of range");
                shared::command_queue.nonblocking_push_back(std::make_tuple("turn_on", outlet));
            });
        srv.bind("turn_off", [&](std::size_t outlet){
                if (outlet < 1 || 16 < outlet)
                    rpc::this_handler().respond_error("Argument out of range");
                shared::command_queue.nonblocking_push_back(std::make_tuple("turn_off", outlet));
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
        const auto device = cl.get("--device", "eaton1");
        const auto address = system_ini->get<std::string>(device, "address");
        const auto port = system_ini->get<std::string>(device, "port");
        // System configuration file is no longer needed
        system_ini.reset();
        boost::thread server_thread(server, argc, argv);
        for (;;)
        {
            try
            {
                Eaton::EPDU<16> epdu(address, port);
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
                        const auto s = epdu.get_state();
                        shared::state.store(s);
                        std::cerr << t.tv_sec << ' ' << t.tv_nsec << ' ' << s << std::endl;
                    }
                    ++quantum;
                    if (quantum == nquanta)
                        quantum = 0;
                    std::tuple<std::string, std::size_t> command;
                    while (shared::command_queue.nonblocking_pull_front(command) == boost::queue_op_status::success)
                    {
                        std::cerr << "command = (" << std::get<0>(command) << ", " << std::get<1>(command) << ")" << std::endl;
                        if (std::get<0>(command) == "turn_on")
                            epdu.turn_on(std::get<1>(command));
                        else if (std::get<0>(command) == "turn_off")
                            epdu.turn_off(std::get<1>(command));
                        else if (std::get<0>(command) == "set_states")
                            epdu.set_state(static_cast<std::uint32_t>(std::get<1>(command)));
                    }
                    ::nanosleep(&delay, 0);
                }
            }
            catch (const Eaton::Exception& e)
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
