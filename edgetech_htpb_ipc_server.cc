#include <algorithm>
#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <variant>
#include <vector>
#include <cstddef>
#include <ctime>
#include "yaml-cpp/yaml.h"
#include "signal_exception.hh"
#include "socket_exception.hh"
#include "command_line.hh"
#include "logger.hh"
#include "timespec.hh"
#include "overload.hh"
#include "edgetech_htpb.hh"
#include "edgetech_htpb_ipc.hh"

namespace
{

inline struct ::timespec&
operator/=(struct ::timespec& lhs, std::size_t rhs)
{
    lhs.tv_nsec += 1000000000 * (lhs.tv_sec % rhs);
    lhs.tv_sec /= rhs;
    lhs.tv_nsec /= rhs;
    return lhs;
}

inline struct ::timespec
operator/(struct ::timespec lhs, std::size_t rhs)
{
    return lhs /= rhs;
}

}       // namespace

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        // System configuration
        const auto config = YAML::LoadFile(cl.get("--config-file", "system_config.yml"));
        const auto period = cl.get<std::time_t>("--period", 5);
        const auto device = cl.get("--device", "htpb1");
        const auto address = cl.get("--address", config[device]["address"].as<std::string>());
        const auto port = cl.get("--port", config[device]["port"].as<std::string>());
        auto logger = Logger::get_logger(device, cl.get("--log-file", device + ".log"));
        // System configuration file is no longer needed
        Edgetech::IPC::HTPB ipc(device);
        for (;;)
        {
            try
            {
                Edgetech::HTPB htpb(address, port);
                __BeginSignalExceptionTryContext1(SIGINT)
                const struct ::timespec delay = { 0, period > 0 ? 100000000 : 0 };
                const std::size_t nquanta = period > 0 ? 10 * period : 1;
                std::size_t quantum = 0;
                bool sample_now = false;
                for (;;)
                {
                    if (quantum == 0 || sample_now)
                    {
                        struct ::timespec start;
                        ::clock_gettime(CLOCK_REALTIME, &start);
                        const auto readings = htpb.get_data();
                        struct ::timespec finish;
                        ::clock_gettime(CLOCK_REALTIME, &finish);
                        std::copy(readings.cbegin(), readings.cend(), ipc.ref_data().readings);
                        ipc.ref_data().timestamp = (start + finish) / 2;
                        logger->info("data = {}", ipc.ref_data());
                        const auto elapsed = finish - start;
                        quantum += 10 * (elapsed.tv_sec + 1e-9 * elapsed.tv_nsec);
                        sample_now = false;
                    }
                    ++quantum;
                    if (quantum >= nquanta)
                        quantum = 0;
                    Edgetech::IPC::HTPB::Command command;
                    unsigned int priority;
                    while (ipc.dequeue_command(command, priority))
                    {
                        logger->info("command = {}", command);
                        std::visit(
                            ext::overload
                            {
                                [](const Edgetech::IPC::HTPB::NoOperation&)
                                {
                                    // no-op
                                },
                                [&sample_now](const Edgetech::IPC::HTPB::Acquire&)
                                {
                                    sample_now = true;
                                }
                            },
                            command
                        );
                    }
                    ::clock_nanosleep(CLOCK_REALTIME, 0, &delay, 0);
                }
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
