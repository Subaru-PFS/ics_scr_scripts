#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <vector>
#include <cstddef>
#include <cstdint>
#include <ctime>
#ifdef USE_EXECV
#  include <unistd.h>
#endif
#include "yaml-cpp/yaml.h"
#include "command_line.hh"
#include "signal_exception.hh"
#include "socket_exception.hh"
#include "smc_modbus.hh"

int
main(int argc, char** argv)
{
    const CommandLine cl(argc, argv);
    // System configuration
    const auto config = YAML::LoadFile(cl.get("--config-file", "system_config.yml"));
    const auto device = cl.get("--device", "smc1");
    const auto address = cl.get("--address", config[device]["address"].as<std::string>());
    const auto port = cl.get("--port", config[device]["port"].as<std::string>());
    const auto slave = cl.get("--slave", config[device]["slave"].as<std::size_t>());
    // System configuration file is no longer needed
#ifdef USE_EXECV
    bool do_exec = false;
#endif
    for (;;)
    {
        // This is one way to recover from a power failure where the computer stayed up
        // but either the Digi terminal server or the SMC chiller went down and later
        // came back up.
        try
        {
            SMC::MODBUS modbus(address, port);
            __BeginSignalExceptionTryContext1(SIGINT)
            for (;;)
            {
                struct ::timespec sample_time;
                ::clock_gettime(CLOCK_REALTIME, &sample_time);
                const std::vector<std::uint16_t> smc_register = modbus.read_registers(slave, 0x0000, 12);
                std::cout << sample_time.tv_sec << ' ' << sample_time.tv_nsec
                          << ' ' << smc_register[0x0000] << ' ' << smc_register[0x0002]
                          << ' ' << smc_register[0x0003] << ' ' << smc_register[0x0004]
                          << ' ' << smc_register[0x0005] << ' ' << smc_register[0x0006]
                          << ' ' << smc_register[0x0007] << ' ' << smc_register[0x0009]
                          << ' ' << smc_register[0x000b] << std::endl;
                const struct ::timespec delay = { 5, 0 };
                ::clock_nanosleep(CLOCK_REALTIME, 0, &delay, 0);
            }
        }
        catch (const SMC::Exception& e)
        {
            std::cerr << e.what() << std::endl;
#ifdef USE_EXECV
            do_exec = true;
            break;
#endif
        }
        catch (const net::exception& e)
        {
            std::cerr << e.what() << std::endl;
#ifdef USE_EXECV
            do_exec = true;
            break;
#endif
        }
        catch (const Signal::Interrupt& e)
        {
            std::cerr << e.what() << std::endl;
            break;
        }
        std::cerr << "*******************************************************************************" << std::endl;
        const struct ::timespec restart_delay = { 30, 0 };
        ::clock_nanosleep(CLOCK_REALTIME, 0, &restart_delay, 0);
    }
#ifdef USE_EXECV
    if (do_exec)
    {
        // This is another way to recover from a power failure.
        std::cerr << "* exec ************************************************************************" << std::endl;
        const struct ::timespec restart_delay = { 30, 0 };
        ::clock_nanosleep(CLOCK_REALTIME, 0, &restart_delay, 0);
        ::execv("/home/hiro/src/pfs-sbr-id/digi_client_tester", argv);
    }
#endif
    return 0;
}
