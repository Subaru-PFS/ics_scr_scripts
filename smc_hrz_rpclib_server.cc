#include <atomic>
#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <tuple>
#include <vector>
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
#include "smc_exception.hh"
#include "smc_hrz.hh"

namespace shared
{

// SMC registers
std::atomic<std::uint16_t> registers[16];
boost::sync_bounded_queue<std::tuple<std::string, std::int16_t> > command_queue(32);

}       // namespace shared

void
server(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    const auto port = cl.get<std::uint16_t>("--port", 55503);
    try
    {
        rpc::server srv(port);
        srv.bind("discharge_temperature?", [&](){ return static_cast<std::int16_t>(shared::registers[0].load()); });
        srv.bind("discharge_flow_rate?", [&](){ return static_cast<std::int16_t>(shared::registers[1].load()); });
        srv.bind("discharge_pressure?", [&](){ return static_cast<std::int16_t>(shared::registers[2].load()); });
        srv.bind("status_flag?", [&](){ return static_cast<std::uint16_t>(shared::registers[4].load()); });
        srv.bind("alarm_flag_1?", [&](){ return static_cast<std::uint16_t>(shared::registers[5].load()); });
        srv.bind("alarm_flag_2?", [&](){ return static_cast<std::uint16_t>(shared::registers[6].load()); });
        srv.bind("set_temperature?", [&](){ return static_cast<std::int16_t>(shared::registers[11].load()); });
        srv.bind("set_flow_rate?", [&](){ return static_cast<std::int16_t>(shared::registers[13].load()); });
        srv.bind("run_state?", [&](){ return !!(shared::registers[4].load() & 0x1); });
        srv.bind("registers?", [&](){
                std::vector<std::uint16_t> registers;
                for (const auto& r: shared::registers)
                    registers.push_back(static_cast<std::uint16_t>(r.load()));
                return registers;
            });
        srv.bind("set_temperature", [&](std::int16_t temperature){
                shared::command_queue.nonblocking_push_back(std::make_tuple("set_temperature", temperature));
            });
        srv.bind("set_flow_rate", [&](std::int16_t flow_rate){
                shared::command_queue.nonblocking_push_back(std::make_tuple("set_flow_rate", flow_rate));
            });
        srv.bind("run_start", [&](){
                shared::command_queue.nonblocking_push_back(std::make_tuple("run_start", 0));
            });
        srv.bind("run_stop", [&](){
                shared::command_queue.nonblocking_push_back(std::make_tuple("run_stop", 0));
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
        std::unique_ptr<IniParser> ini(
            new IniParser(cl.get("--configuration", "system.ini")));
        const auto period = cl.get<std::time_t>("--period", 5);
        const auto device = cl.get("--device", "smc1");
        const auto address = cl.get("--address", ini->get<std::string>(device, "address"));
        const auto port = cl.get("--port", ini->get<std::string>(device, "port"));
        const auto slave = cl.get("--slave", ini->get<std::uint8_t>(device, "slave"));
        // System configuration file is no longer needed
        ini.reset();
        boost::thread server_thread(server, argc, argv);
        for (;;)
        {
            try
            {
                SMC::HRZThermoChiller smc(address, port, slave);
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
                        const auto registers = smc.read_registers(0x0000, 16);
                        for (auto i = 0; i != 16; ++i)
                            shared::registers[i].store(registers[i]);
                        std::cerr << t.tv_sec << ' ' << t.tv_nsec
                                  << ' ' << registers[0x0000] << ' ' << registers[0x0001]
                                  << ' ' << registers[0x0002] << ' ' << registers[0x0003]
                                  << ' ' << registers[0x0004] << ' ' << registers[0x0005]
                                  << ' ' << registers[0x0006] << ' ' << registers[0x000b]
                                  << ' ' << registers[0x000c] << ' ' << registers[0x000d] << std::endl;
                    }
                    ++quantum;
                    if (quantum == nquanta)
                        quantum = 0;
                    std::tuple<std::string, std::int16_t> command;
                    while (shared::command_queue.nonblocking_pull_front(command) == boost::queue_op_status::success)
                    {
                        std::cerr << "command = (" << std::get<0>(command) << ", " << std::get<1>(command) << ")" << std::endl;
                        if (std::get<0>(command) == "set_temperature")
                            smc.set_temperature(std::get<1>(command));
                        else if (std::get<0>(command) == "set_flow_rate")
                            smc.set_flow_rate(std::get<1>(command));
                        else if (std::get<0>(command) == "run_start")
                            smc.run_start();
                        else if (std::get<0>(command) == "run_stop")
                            smc.run_stop();
                    }
                    ::nanosleep(&delay, 0);
                }
            }
            catch (const SMC::Exception& e)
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
