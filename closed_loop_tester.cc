#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <vector>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <ctime>
#include "boost/circular_buffer.hpp"
#include "command_line.hh"
#include "ini_parser.hh"
#include "signal_exception.hh"
#include "keys_scpi.hh"
#include "smc_modbus.hh"
#include "pid_controller.hh"

int
main(int argc, char** argv)
{
    const CommandLine cl(argc, argv);
    try
    {
        // System configuration
        std::unique_ptr<IniParser> ini(
            new IniParser(cl.get("--configuration", "system.ini")));
        const auto smc_device = cl.get("--smc-device", "smc1");
        const auto smc_address = cl.get("--smc-address", ini->get<std::string>(smc_device, "address"));
        const auto smc_port = cl.get("--smc-port", ini->get<std::string>(smc_device, "port"));
        const auto smc_slave = cl.get("--slave", ini->get<std::uint8_t>(smc_device, "slave"));
        const auto keys_device = cl.get("--keys-device", "keys1");
        const auto keys_address = cl.get("--keys-address", ini->get<std::string>(keys_device, "address"));
        const auto keys_port = cl.get("--keys-port", ini->get<std::string>(keys_device, "port"));
        // System configuration file is no longer needed
        ini.reset();
        KEYS::SCPI scpi(keys_address, keys_port);
        SMC::MODBUS modbus(smc_address, smc_port);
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
        scpi.execute("CONFIGURE:TEMPERATURE TCOUPLE,J,(@101)");
        scpi.execute("ROUTE:SCAN (@101)");
        //scpi.execute("CONFIGURE:TEMPERATURE TCOUPLE,J,(@101:120)");
        //scpi.execute("ROUTE:SCAN (@101:120)");
        __BeginSignalExceptionTryContext1(SIGINT)
        for (;;)
        {
            struct ::timespec sample_time;
            ::clock_gettime(CLOCK_REALTIME, &sample_time);
            scpi.execute("TRIGGER:COUNT 1");
            const auto process_temperature = scpi.query<double>("READ?");
            const auto smc_registers = modbus.read_registers(smc_slave, 0x0000, 12);
            const auto discharge_temperature = static_cast<std::int16_t>(smc_registers[0x0000]) / 10.0;
            std::cerr << "discharge_temperature = " << discharge_temperature << std::endl;
            pidc.process_value(process_temperature, sample_time);
            std::cout << sample_time.tv_sec << ' ' << sample_time.tv_nsec
                      << ' ' << smc_registers[0x0000] << ' ' << smc_registers[0x0002]
                      << ' ' << smc_registers[0x0003] << ' ' << smc_registers[0x0004]
                      << ' ' << smc_registers[0x0005] << ' ' << smc_registers[0x0006]
                      << ' ' << smc_registers[0x0007] << ' ' << smc_registers[0x0009]
                      << ' ' << smc_registers[0x000b]
                      << ' ' << process_temperature << ' ' << pidc.control_value() << std::endl;
            control_ivalue.push_front(static_cast<std::int16_t>(std::round(pidc.control_value() * 10.0)));
            if (control_ivalue.size() > 1 && std::abs(control_ivalue[0] - control_ivalue[1]) == 1)
                control_ivalue[0] = static_cast<std::int16_t>(
                    std::round((pidc.control_value() - (control_ivalue[0] - control_ivalue[1]) * control_hysteresis) * 10.0));
            if (control_ivalue.size() < 2 || control_ivalue[0] != control_ivalue[1])
            {
                modbus.write_register(
                    smc_slave, 0x000b, static_cast<std::uint16_t>(control_ivalue[0]));
                std::cerr << "*** setpoint_value = ";
                if (control_ivalue.size() == 2)
                    std::cerr << control_ivalue[1] << " -> ";
                std::cerr << control_ivalue[0] << " ***" << std::endl;
            }
            pidc.sleep(sampling_interval);
        }
    }
    catch (const KEYS::Exception& e)
    {
        std::cerr << e.what() << std::endl;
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
