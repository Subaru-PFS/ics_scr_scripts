#include <exception>
#include <iostream>
#include <memory>
#include <mutex>
#include <string>
#include <vector>
#include <cstdint>
#include <cmath>
#include <ctime>
#include "boost/thread.hpp"

#include "rpc/server.h"
#include "rpc/this_handler.h"

#include "signal_exception.hh"
#include "command_line.hh"
#include "ini_parser.hh"
#include "smc_exception.hh"
#include "smc_hrs.hh"

void
server(CommandLine& cl, std::shared_ptr<SMC::HRSThermoChiller> c, std::mutex& m)
{
    const auto port = cl.get<std::uint16_t>("--port", 55503);
    rpc::server srv(port);
    srv.bind("discharge_temperature?", [&](){ std::lock_guard<std::mutex> l(m); return c->discharge_temperature(); });
    srv.bind("discharge_pressure?", [&](){ std::lock_guard<std::mutex> l(m); return c->discharge_pressure(); });
    srv.bind("status_flag_1?", [&](){ std::lock_guard<std::mutex> l(m); return c->status_flag_1(); });
    srv.bind("status_flag_2?", [&](){ std::lock_guard<std::mutex> l(m); return c->status_flag_2(); });
    srv.bind("alarm_flag_1?", [&](){ std::lock_guard<std::mutex> l(m); return c->alarm_flag_1(); });
    srv.bind("alarm_flag_2?", [&](){ std::lock_guard<std::mutex> l(m); return c->alarm_flag_2(); });
    srv.bind("alarm_flag_3?", [&](){ std::lock_guard<std::mutex> l(m); return c->alarm_flag_3(); });
    srv.bind("set_temperature?", [&](){ std::lock_guard<std::mutex> l(m); return c->set_temperature(); });
    srv.bind("run_state?", [&](){ std::lock_guard<std::mutex> l(m); return c->run_state(); });
    srv.bind("registers?", [&](){ std::lock_guard<std::mutex> l(m); return c->read_registers(0x0000, 12); });
    srv.bind("set_temperature", [&](std::int16_t temperature){ std::lock_guard<std::mutex> l(m); c->set_temperature(temperature); });
    srv.bind("run_start", [&](){ std::lock_guard<std::mutex> l(m); c->run_start(); });
    srv.bind("run_stop", [&](){ std::lock_guard<std::mutex> l(m); c->run_stop(); });
    srv.run();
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
        std::shared_ptr<SMC::HRSThermoChiller> c(new SMC::HRSThermoChiller(address, port, slave));
        std::mutex m;
        boost::thread server_thread(server, std::ref(cl), c, std::ref(m));
        try
        {
            __BeginSignalExceptionTryContext1(SIGINT)
            for (;;)
            {
                struct ::timespec t;
                ::clock_gettime(CLOCK_REALTIME, &t);
                {
                    std::lock_guard<std::mutex> l(m);
                    const auto smc_registers = c->read_registers(0x0000, 16);
                    std::cerr << t.tv_sec << ' ' << t.tv_nsec
                              << ' ' << smc_registers[0x0000] << ' ' << smc_registers[0x0002]
                              << ' ' << smc_registers[0x0003] << ' ' << smc_registers[0x0004]
                              << ' ' << smc_registers[0x0005] << ' ' << smc_registers[0x0006]
                              << ' ' << smc_registers[0x0007] << ' ' << smc_registers[0x0009]
                              << ' ' << smc_registers[0x000b] << ' ' << smc_registers[0x000c] << std::endl;
                }
                const struct ::timespec delay = { period > 0 ? period - 1 : 0, period > 0 ? 800000000 : 0 };
                ::nanosleep(&delay, 0);
            }
        }
        catch (const Signal::Interrupt& e)
        {
            std::cerr << e.what() << std::endl;
        }
        ::pthread_cancel(server_thread.native_handle());
        ::pthread_join(server_thread.native_handle(), 0);
    }
    catch (const SMC::Exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
