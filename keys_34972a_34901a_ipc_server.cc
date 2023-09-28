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
#include "keys_exception.hh"
#include "keys_scpi.hh"
#include "keys_34972a_34901a_utility.hh"
#include "keys_34972a_34901a_ipc.hh"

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
        const auto device = cl.get("--device", "keys1");
        const auto address = cl.get("--address", config[device]["address"].as<std::string>());
        const auto port = cl.get("--port", config[device]["port"].as<std::string>());
        const auto timeout = cl.get("--timeout", config[device]["timeout"].as<std::time_t>());
        const auto command_file = cl.get("--command-file", config[device]["command_file"].as<std::string>());
        auto logger = Logger::get_logger(device, cl.get("--log-file", device + ".log"));
        // System configuration file is no longer needed
        KEYS::IPC::DAQ ipc(device);
        for (;;)
        {
            try
            {
                KEYS::SCPI scpi(address, port, timeout);
                KEYS::initialize_from_file(scpi, command_file);
                const auto scan_list = KEYS::to_index(KEYS::get_scan_list(scpi));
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
                        scpi.execute("TRIGGER:COUNT 1");
                        const auto readings = scpi.query<std::vector<double> >("READ?");
                        struct ::timespec finish;
                        ::clock_gettime(CLOCK_REALTIME, &finish);
                        if (readings.size() > scan_list.size())
                            throw KEYS::Exception("Too many readings");
                        else if (readings.size() < scan_list.size())
                            throw KEYS::Exception("Too few readings");
                        auto it = scan_list.cbegin();
                        for (const auto& reading: readings)
                            ipc.ref_data().readings[*it++] = reading;
                        ipc.ref_data().timestamp = (start + finish) / 2;
                        logger->info("data = {}", ipc.ref_data());
                        const auto elapsed = finish - start;
                        quantum += 10 * (elapsed.tv_sec + 1e-9 * elapsed.tv_nsec);
                        sample_now = false;
                    }
                    ++quantum;
                    if (quantum >= nquanta)
                        quantum = 0;
                    KEYS::IPC::DAQ::Command command;
                    unsigned int priority;
                    while (ipc.dequeue_command(command, priority))
                    {
                        logger->info("command = {}", command);
                        std::visit(
                            ext::overload
                            {
                                [](const KEYS::IPC::DAQ::NoOperation&)
                                {
                                    // no-op
                                },
                                [&sample_now](const KEYS::IPC::DAQ::Acquire&)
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
