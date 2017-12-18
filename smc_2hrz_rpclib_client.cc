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
        const auto smc1_port = cl.get<std::uint16_t>("--smc1-port", 55503);
        const auto smc2_port = cl.get<std::uint16_t>("--smc2-port", 55504);
        rpc::client smc1_proxy(host, smc1_port);
        rpc::client smc2_proxy(host, smc2_port);
        try
        {
            __BeginSignalExceptionTryContext1(SIGINT)
            for (;;)
            {
                struct ::timespec t;
                ::clock_gettime(CLOCK_REALTIME, &t);
                std::cerr << "smc1.discharge_temperature = " << smc1_proxy.call("discharge_temperature?").as<std::int16_t>() << std::endl;
                std::cerr << "smc1.discharge_flow_rate = " << smc1_proxy.call("discharge_flow_rate?").as<std::int16_t>() << std::endl;
                std::cerr << "smc1.discharge_pressure = " << smc1_proxy.call("discharge_pressure?").as<std::int16_t>() << std::endl;
                std::cerr << "smc1.set_temperature = " << smc1_proxy.call("set_temperature?").as<std::int16_t>() << std::endl;
                std::cerr << "smc1.set_flow_rate = " << smc1_proxy.call("set_flow_rate?").as<std::int16_t>() << std::endl;
                std::cerr << "smc1.status_flag = " << smc1_proxy.call("status_flag?").as<std::uint16_t>() << std::endl;
                std::cerr << "smc1.alarm_flag_1 = " << smc1_proxy.call("alarm_flag_1?").as<std::uint16_t>() << std::endl;
                std::cerr << "smc1.alarm_flag_2 = " << smc1_proxy.call("alarm_flag_2?").as<std::uint16_t>() << std::endl;
                std::cerr << "smc1.run_state = " << smc1_proxy.call("run_state?").as<bool>() << std::endl;
                std::cerr << "smc2.discharge_temperature = " << smc2_proxy.call("discharge_temperature?").as<std::int16_t>() << std::endl;
                std::cerr << "smc2.discharge_flow_rate = " << smc2_proxy.call("discharge_flow_rate?").as<std::int16_t>() << std::endl;
                std::cerr << "smc2.discharge_pressure = " << smc2_proxy.call("discharge_pressure?").as<std::int16_t>() << std::endl;
                std::cerr << "smc2.set_temperature = " << smc2_proxy.call("set_temperature?").as<std::int16_t>() << std::endl;
                std::cerr << "smc2.set_flow_rate = " << smc2_proxy.call("set_flow_rate?").as<std::int16_t>() << std::endl;
                std::cerr << "smc2.status_flag = " << smc2_proxy.call("status_flag?").as<std::uint16_t>() << std::endl;
                std::cerr << "smc2.alarm_flag_1 = " << smc2_proxy.call("alarm_flag_1?").as<std::uint16_t>() << std::endl;
                std::cerr << "smc2.alarm_flag_2 = " << smc2_proxy.call("alarm_flag_2?").as<std::uint16_t>() << std::endl;
                std::cerr << "smc2.run_state = " << smc2_proxy.call("run_state?").as<bool>() << std::endl;
                const auto smc1_registers = smc1_proxy.call("registers?").as<std::vector<std::uint16_t> >();
                const auto smc2_registers = smc2_proxy.call("registers?").as<std::vector<std::uint16_t> >();
                std::cerr << t.tv_sec << ' ' << t.tv_nsec
                          << ' ' << smc1_registers[0x0000] << ' ' << smc1_registers[0x0001]
                          << ' ' << smc1_registers[0x0002] << ' ' << smc1_registers[0x0003]
                          << ' ' << smc1_registers[0x0004] << ' ' << smc1_registers[0x0005]
                          << ' ' << smc1_registers[0x0006] << ' ' << smc1_registers[0x000b]
                          << ' ' << smc1_registers[0x000c] << ' ' << smc1_registers[0x000d]
                          << ' ' << smc2_registers[0x0000] << ' ' << smc2_registers[0x0001]
                          << ' ' << smc2_registers[0x0002] << ' ' << smc2_registers[0x0003]
                          << ' ' << smc2_registers[0x0004] << ' ' << smc2_registers[0x0005]
                          << ' ' << smc2_registers[0x0006] << ' ' << smc2_registers[0x000b]
                          << ' ' << smc2_registers[0x000c] << ' ' << smc2_registers[0x000d] << std::endl;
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
