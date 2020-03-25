#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <vector>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <ctime>
#include "yaml-cpp/yaml.h"
#include "command_line.hh"
#include "signal_exception.hh"
#include "keys_scpi.hh"
#include "smc_modbus.hh"

int
main(int argc, char** argv)
{
    const CommandLine cl(argc, argv);
    try
    {
        // System configuration
        const auto config = YAML::LoadFile(cl.get("--config-file", "system_config.yml"));
        const auto smc_device = cl.get("--smc-device", "smc1");
        const auto smc_address = cl.get("--smc-address", config[smc_device]["address"].as<std::string>());
        const auto smc_port = cl.get("--smc-port", config[smc_device]["port"].as<std::string>());
        const auto smc_slave = cl.get("--slave", config[smc_device]["slave"].as<std::size_t>());
        const auto keys_device = cl.get("--keys-device", "keys1");
        const auto keys_address = cl.get("--keys-address", config[keys_device]["address"].as<std::string>());
        const auto keys_port = cl.get("--keys-port", config[keys_device]["port"].as<std::string>());
        // System configuration file is no longer needed
        const auto period = cl.get<std::time_t>("--period", 5);
        const auto step_delay = cl.get<std::time_t>("--step_delay", 600);
        const auto setpoint_value = cl.get<double>("--setpoint-value", 20.0);
        KEYS::SCPI scpi(keys_address, keys_port);
        SMC::MODBUS modbus(smc_address, smc_port);
        scpi.execute("CONFIGURE:TEMPERATURE TCOUPLE,J,(@101)");
        scpi.execute("ROUTE:SCAN (@101)");
        //scpi.execute("CONFIGURE:TEMPERATURE TCOUPLE,J,(@101:120)");
        //scpi.execute("ROUTE:SCAN (@101:120)");
        __BeginSignalExceptionTryContext1(SIGINT)
        struct ::timespec start_time;
        ::clock_gettime(CLOCK_REALTIME, &start_time);
        bool step = true;
        for (;;)
        {
            struct ::timespec sample_time;
            ::clock_gettime(CLOCK_REALTIME, &sample_time);
            if (step && sample_time.tv_sec - start_time.tv_sec >= step_delay)
            {
                const std::int16_t setpoint_ivalue = static_cast<std::int16_t>(std::round(setpoint_value * 10.0));
                modbus.write_register(smc_slave, 0x000b, static_cast<std::uint16_t>(setpoint_ivalue));
                std::cerr << "*** setpoint_value = " << setpoint_value << " (" << setpoint_ivalue << ") ***" << std::endl;
                step = false;
            }
            scpi.execute("TRIGGER:COUNT 1");
            const double process_temperature = scpi.query<double>("READ?");
            const std::vector<std::uint16_t> smc_registers = modbus.read_registers(smc_slave, 0x0000, 12);
            const double discharge_temperature = static_cast<std::int16_t>(smc_registers[0x0000]) / 10.0;
            std::cerr << "process_temperature = " << process_temperature << std::endl;
            std::cerr << "discharge_temperature = " << discharge_temperature << std::endl;
            std::cout << sample_time.tv_sec << ' ' << sample_time.tv_nsec
                      << ' ' << smc_registers[0x0000] << ' ' << smc_registers[0x0002]
                      << ' ' << smc_registers[0x0003] << ' ' << smc_registers[0x0004]
                      << ' ' << smc_registers[0x0005] << ' ' << smc_registers[0x0006]
                      << ' ' << smc_registers[0x0007] << ' ' << smc_registers[0x0009]
                      << ' ' << smc_registers[0x000b]
                      << ' ' << process_temperature << " 0" << std::endl;
            const struct ::timespec delay = { period > 0 ? period - 1 : 0, period > 0 ? 800000000 : 0 };
            ::clock_nanosleep(CLOCK_REALTIME, 0, &delay, 0);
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
