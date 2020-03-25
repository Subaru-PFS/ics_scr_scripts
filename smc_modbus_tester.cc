#include <algorithm>
#include <exception>
#include <iostream>
#include <vector>
#include <cstddef>
#include <cstdint>
#include <ctime>
#include "yaml-cpp/yaml.h"
#include "signal_exception.hh"
#include "command_line.hh"
#include "smc_exception.hh"
#include "smc_modbus.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        // System configuration
        const auto config = YAML::LoadFile(cl.get("--config-file", "system_config.yml"));
        const std::time_t period = std::max(
            static_cast<std::time_t>(1), cl.get<std::time_t>("--period", 5));
        const auto device = cl.get("--device", "smc1");
        const auto address = cl.get("--address", config[device]["address"].as<std::string>());
        const auto port = cl.get("--port", config[device]["port"].as<std::string>());
        const auto slave = cl.get("--slave", config[device]["slave"].as<std::size_t>());
        // System configuration file is no longer needed
        SMC::MODBUS modbus(address, port);
        __BeginSignalExceptionTryContext1(SIGINT)
        for (;;)
        {
            struct ::timespec sample_time;
            ::clock_gettime(CLOCK_REALTIME, &sample_time);
            const std::vector<std::uint16_t> smc_register = modbus.read_registers(slave, 0x0000, 12);
            std::cerr << sample_time.tv_sec << ' ' << sample_time.tv_nsec
                      << ' ' << smc_register[0x0000] << ' ' << smc_register[0x0002]
                      << ' ' << smc_register[0x0003] << ' ' << smc_register[0x0004]
                      << ' ' << smc_register[0x0005] << ' ' << smc_register[0x0006]
                      << ' ' << smc_register[0x0007] << ' ' << smc_register[0x0009]
                      << ' ' << smc_register[0x000b] << std::endl;
            const struct ::timespec delay = { period - 1, 900000000 };
            ::clock_nanosleep(CLOCK_REALTIME, 0, &delay, 0);
        }
    }
    catch (const SMC::Exception& e)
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
