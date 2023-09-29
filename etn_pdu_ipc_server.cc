#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <variant>
#include <cstddef>
#include <ctime>
#include "yaml-cpp/yaml.h"
#include "signal_exception.hh"
#include "socket_exception.hh"
#include "command_line.hh"
#include "logger.hh"
#include "overload.hh"
#include "etn_exception.hh"
#include "etn_pdu.hh"
#include "etn_pdu_ipc.hh"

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
        ETN::IPC::PDU ipc(device);
        for (;;)
        {
            try
            {
                ETN::PDU<16> pdu(address, port);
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
                        auto states = pdu.get_state();
                        for (auto& state: ipc.ref_data().states)
                        {
                            state = states & 1;
                            states >>= 1;
                        }
                        ipc.ref_data().timestamp = timestamp;
                        logger->info("data = {}", ipc.ref_data());
                    }
                    ++quantum;
                    if (quantum >= nquanta)
                        quantum = 0;
                    ETN::IPC::PDU::Command command;
                    unsigned int priority;
                    while (ipc.dequeue_command(command, priority))
                    {
                        logger->info("command = {}", command);
                        std::visit(
                            ext::overload
                            {
                                [](const ETN::IPC::PDU::NoOperation&)
                                {
                                    // no-op
                                },
                                [&pdu](const ETN::IPC::PDU::SetState& command)
                                {
                                    pdu.set_state(command.outlet, command.state);
                                },
                                [&pdu](const ETN::IPC::PDU::TurnOn& command)
                                {
                                    pdu.turn_on(command.outlet);
                                },
                                [&pdu](const ETN::IPC::PDU::TurnOff& command)
                                {
                                    pdu.turn_off(command.outlet);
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
