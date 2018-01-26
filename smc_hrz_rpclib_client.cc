#include <exception>
#include <iostream>
#include <string>
#include <vector>
#include <cstdint>
#include <ctime>

#include "rpc/client.h"
#include "rpc/rpc_error.h"

#include "signal_exception.hh"
#include "command_line.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        const auto period = cl.get<std::time_t>("--period", 5);
        const auto host = cl.get<std::string>("--host", "localhost");
        const auto port = cl.get<std::uint16_t>("--port", 55504);
        rpc::client rpc(host, port);
        try
        {
            __BeginSignalExceptionTryContext1(SIGINT)
            for (;;)
            {
                struct ::timespec t;
                ::clock_gettime(CLOCK_REALTIME, &t);
                std::cerr << "discharge_temperature = " << rpc.call("discharge_temperature?").as<std::int16_t>() << std::endl;
                std::cerr << "discharge_flow_rate = " << rpc.call("discharge_flow_rate?").as<std::int16_t>() << std::endl;
                std::cerr << "discharge_pressure = " << rpc.call("discharge_pressure?").as<std::int16_t>() << std::endl;
                std::cerr << "set_temperature = " << rpc.call("set_temperature?").as<std::int16_t>() << std::endl;
                std::cerr << "set_flow_rate = " << rpc.call("set_flow_rate?").as<std::int16_t>() << std::endl;
                std::cerr << "status_flag = " << rpc.call("status_flag?").as<std::uint16_t>() << std::endl;
                std::cerr << "alarm_flag_1 = " << rpc.call("alarm_flag_1?").as<std::uint16_t>() << std::endl;
                std::cerr << "alarm_flag_2 = " << rpc.call("alarm_flag_2?").as<std::uint16_t>() << std::endl;
                std::cerr << "run_state = " << rpc.call("run_state?").as<bool>() << std::endl;
                const auto registers = rpc.call("registers?").as<std::vector<std::uint16_t> >();
                std::cerr << t.tv_sec << ' ' << t.tv_nsec
                          << ' ' << registers[0x0000] << ' ' << registers[0x0001]
                          << ' ' << registers[0x0002] << ' ' << registers[0x0003]
                          << ' ' << registers[0x0004] << ' ' << registers[0x0005]
                          << ' ' << registers[0x0006] << ' ' << registers[0x000b]
                          << ' ' << registers[0x000c] << ' ' << registers[0x000d] << std::endl;
                const struct ::timespec delay = { period > 0 ? period - 1 : 0, period > 0 ? 800000000 : 0 };
                ::nanosleep(&delay, 0);
            }
        }
        catch (const Signal::Interrupt& e)
        {
            std::cerr << e.what() << std::endl;
        }
    }
    catch (rpc::rpc_error& e)
    {
        std::cerr << e.what() << std::endl;
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
