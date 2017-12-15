#include <exception>
#include <iostream>
#include <string>
#include <vector>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <ctime>
#include "boost/circular_buffer.hpp"
#include "command_line.hh"
#include "signal_exception.hh"

#include "Ice/Ice.h"
#include "smc_hrz_ice.hh"
#include "keysight_scpi_ice.hh"

#include "pid_controller.hh"

int
main(int argc, char** argv)
{
    const CommandLine cl(argc, argv);
    try
    {
        const auto host = cl.get("--host", "localhost");
        const auto smc_port = cl.get("--smc-port", "55511");
        const auto keysight_port = cl.get("--keysight-port", "55513");
        Ice::CommunicatorHolder communicator(argc, argv);
        auto smc_proxy = Ice::uncheckedCast<SMC::HRZThermoChillerIcePrx>(
            communicator->stringToProxy(("HRZThermoChiller:default -h " + host + " -p " + smc_port).c_str())
            );
        auto keysight_proxy = Ice::uncheckedCast<Keysight::SCPIIcePrx>(
            communicator->stringToProxy(("SCPI:default -h " + host + " -p " + keysight_port).c_str())
            );
        PIDController pidc;
        pidc.setpoint_value(cl.get("--target-temperature", 20.0));
        pidc.offset_value(cl.get("--offset-temperature", 0.0));
        pidc.proportional_gain(cl.get("--proportional-gain", 1.0));
        pidc.integral_gain(cl.get("--integral-gain", 0.005));
        pidc.integral_limit(cl.get("--integral-limit", 1.0));
        pidc.back_calculation_gain(cl.get("--back-calculation-gain", 1.0));
        pidc.control_limit(cl.get("--control-limit", 1.0));
        const auto control_hysteresis = cl.get("--control-hysteresis", 0.0);
        const auto sampling_interval = cl.get<std::time_t>("--sampling-interval", 5);
        boost::circular_buffer<std::int16_t> control_ivalue(2);
        __BeginSignalExceptionTryContext1(SIGINT)
        for (;;)
        {
            struct ::timespec sample_time;
            ::clock_gettime(CLOCK_REALTIME, &sample_time);
            const auto process_temperature = keysight_proxy->read();
            const auto smc_registers = smc_proxy->read_registers(0x0000, 16);
            const double discharge_temperature = static_cast<std::int16_t>(smc_registers[0x0000]) / 10.0;
            std::cerr << "discharge_temperature = " << discharge_temperature << std::endl;
            pidc.process_value(process_temperature[0], sample_time);
            std::cout << sample_time.tv_sec << ' ' << sample_time.tv_nsec
                      << ' ' << smc_registers[0x0000] << ' ' << smc_registers[0x0002]
                      << ' ' << smc_registers[0x0003] << ' ' << smc_registers[0x0004]
                      << ' ' << smc_registers[0x0005] << ' ' << smc_registers[0x0006]
                      << ' ' << smc_registers[0x0007] << ' ' << smc_registers[0x0009]
                      << ' ' << smc_registers[0x000b]
                      << ' ' << process_temperature[0] << ' ' << pidc.control_value() << std::endl;
            control_ivalue.push_front(static_cast<std::int16_t>(std::round(pidc.control_value() * 10.0)));
            if (control_ivalue.size() > 1 && std::abs(control_ivalue[0] - control_ivalue[1]) == 1)
                control_ivalue[0] = static_cast<std::int16_t>(
                    std::round((pidc.control_value() - (control_ivalue[0] - control_ivalue[1]) * control_hysteresis) * 10.0));
            if (control_ivalue.size() < 2 || control_ivalue[0] != control_ivalue[1])
            {
                smc_proxy->set_temperature_setter(control_ivalue[0]);
                std::cerr << "*** setpoint_value = ";
                if (control_ivalue.size() == 2)
                    std::cerr << control_ivalue[1] << " -> ";
                std::cerr << control_ivalue[0] << " ***" << std::endl;
            }
            pidc.sleep(sampling_interval);
        }
    }
    catch (const Signal::Interrupt& e)
    {
        std::cerr << e.what() << std::endl;
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
