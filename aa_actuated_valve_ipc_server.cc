#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <tuple>
#include <variant>
#include <vector>
#include <cstddef>
#include <ctime>
#include "yaml-cpp/yaml.h"
#include "signal_exception.hh"
#include "socket_exception.hh"
#include "command_line.hh"
#include "logger.hh"
#include "overload.hh"
#include "etn_exception.hh"
#include "keys_exception.hh"
#include "aa_actuated_valve.hh"
#include "aa_actuated_valve_ipc.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        // System configuration
        const auto config = YAML::LoadFile(cl.get("--config-file", "system_config.yml"));
        const auto period = cl.get<std::time_t>("--period", 5);
        const auto device = cl.get("--device", "etn1");
        const auto address = cl.get("--address", config[device]["address"].as<std::string>());
        const auto port = cl.get("--port", config[device]["port"].as<std::string>());
        auto logger = Logger::get_logger(device, cl.get("--log-file", device + ".log"));
        // System configuration file is no longer needed
        AA::IPC::ActuatedValve ipc(device);
        for (;;)
        {
            try
            {
                AA::ActuatedValve<8> av(address, port);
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
                        std::vector<std::tuple<bool, bool> > states;
                        for (std::size_t valve = 1; valve <= 8; ++valve)
                        {
                            states.push_back(av.get_state(valve));
                            ipc.ref_data().states[valve - 1] = static_cast<std::int32_t>(std::get<0>(states.back())) | (static_cast<std::int32_t>(std::get<1>(states.back())) << 1);
                        }
                        ipc.ref_data().timestamp = timestamp;
                        logger->info("data = {}", ipc.ref_data());
                    }
                    ++quantum;
                    if (quantum >= nquanta)
                        quantum = 0;
                    AA::IPC::ActuatedValve::Command command;
                    unsigned int priority;
                    while (ipc.dequeue_command(command, priority))
                    {
                        logger->info("command = {}", command);
                        std::visit(
                            ext::overload
                            {
                                [](const AA::IPC::ActuatedValve::NoOperation&)
                                {
                                    // no-op
                                },
                                [&av](const AA::IPC::ActuatedValve::SetValveState& command)
                                {
                                    av.set_valve_state(command.valve, command.state);
                                },
                                [&av](const AA::IPC::ActuatedValve::SetPowerState& command)
                                {
                                    av.set_power_state(command.valve, command.state);
                                },
                                [&av](const AA::IPC::ActuatedValve::SetState& command)
                                {
                                    av.set_state(command.valve, {command.valve_state, command.power_state});
                                }
                            },
                            command
                        );
                    }
                    ::clock_nanosleep(CLOCK_REALTIME, 0, &delay, 0);
                }
            }
            catch (const ETN::Exception& e)
            {
                logger->error(e.what());
            }
            catch (const KEYS::Exception& e)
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
