#include <algorithm>
#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <variant>
#include <cstddef>
#include <cstdint>
#include <ctime>
#include "yaml-cpp/yaml.h"
#include "signal_exception.hh"
#include "socket_exception.hh"
#include "command_line.hh"
#include "logger.hh"
#include "overload.hh"
#include "smc_exception.hh"
#include "smc_hrz.hh"
#include "smc_hrz_ipc.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        // System configuration
        const auto config = YAML::LoadFile(cl.get("--config-file", "system_config.yml"));
        const auto period = cl.get<std::time_t>("--period", 5);
        const auto device = cl.get("--device", "smc1");
        const auto address = cl.get("--address", config[device]["address"].as<std::string>());
        const auto port = cl.get("--port", config[device]["port"].as<std::string>());
        const auto slave = cl.get("--slave", config[device]["slave"].as<std::size_t>());
        auto logger = Logger::get_logger(device, cl.get("--log-file", device + ".log"));
        // System configuration file is no longer needed
        SMC::IPC::HRZ ipc(device);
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
                        struct ::timespec timestamp;
                        ::clock_gettime(CLOCK_REALTIME, &timestamp);
                        const auto registers = smc.read_registers(0x0000, 16);
                        std::copy(registers.cbegin(), registers.cend(), ipc.ref_data().registers);
                        ipc.ref_data().timestamp = timestamp;
                        logger->info("data = {}", ipc.ref_data());
                    }
                    ++quantum;
                    if (quantum >= nquanta)
                        quantum = 0;
                    SMC::IPC::HRZ::Command command;
                    unsigned int priority;
                    while (ipc.dequeue_command(command, priority))
                    {
                        logger->info("command = {}", command);
                        std::visit(
                            ext::overload
                            {
                                [](const SMC::IPC::HRZ::NoOperation&)
                                {
                                    // no-op
                                },
                                [&smc](const SMC::IPC::HRZ::SetTemperature& command)
                                {
                                    smc.set_temperature(static_cast<std::int16_t>(command.data));
                                },
                                [&smc](const SMC::IPC::HRZ::SetFlowRate& command)
                                {
                                    smc.set_flow_rate(static_cast<std::int16_t>(command.data));
                                },
                                [&smc](const SMC::IPC::HRZ::RunStart&)
                                {
                                    smc.run_start();
                                },
                                [&smc](const SMC::IPC::HRZ::RunStop&)
                                {
                                    smc.run_stop();
                                }
                            },
                            command
                        );
                    }
                    ::clock_nanosleep(CLOCK_REALTIME, 0, &delay, 0);
                }
            }
            catch (const SMC::Exception& e)
            {
                logger->error(e.what());
            }
            catch (const net::exception& e)
            {
                logger->error(e.what());
            }
            catch (const Signal::Interrupt& e)
            {
                logger->warn(e.what());
                break;
            }
            const struct ::timespec restart_delay = { period, 0 };
            ::clock_nanosleep(CLOCK_REALTIME, 0, &restart_delay, 0);
        }
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
