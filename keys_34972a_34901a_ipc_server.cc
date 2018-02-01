#include <algorithm>
#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <vector>
#include <cstddef>
#include <ctime>
#include "yaml-cpp/yaml.h"

#include "keys_34972a_34901a_ipc.hh"

#include "signal_exception.hh"
#include "socket_exception.hh"
#include "command_line.hh"
#include "logger.hh"
#include "keys_exception.hh"
#include "keys_scpi.hh"
#include "keys_34972a_34901a_utility.hh"

inline std::ostream&
operator<<(std::ostream& os, const KEYS::DAQData& data)
{
    for (const auto& reading: data.readings)
        if (&reading == &data.readings[0])
            os << reading;
        else
            os << ' ' << reading;
    return os;
}

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        // System configuration
        const auto config = YAML::LoadFile(cl.get("--config-file", "system.yaml"));
        const auto period = cl.get<std::time_t>("--period", 5);
        const auto device = cl.get("--device", "keys1");
        const auto address = cl.get("--address", config[device]["address"].as<std::string>());
        const auto port = cl.get("--port", config[device]["port"].as<std::string>());
        const auto command_file = cl.get("--command-file", config[device]["command_file"].as<std::string>());
        auto logger = Logger::get_logger(device, cl.get("--log-file", device + ".log"));
        // System configuration file is no longer needed
        KEYS::DAQIPC ipc(device);
        for (;;)
        {
            try
            {
                KEYS::SCPI scpi(address, port);
                KEYS::initialize_from_file(scpi, command_file);
                const auto scan_list = KEYS::to_index(KEYS::get_scan_list(scpi));
                __BeginSignalExceptionTryContext1(SIGINT)
                const struct ::timespec delay = { 0, period > 0 ? 100000000 : 0 };
                const std::size_t nquanta = period > 0 ? 10 * period : 1;
                std::size_t quantum = 0;
                for (;;)
                {
                    if (quantum == 0)
                    {
                        struct ::timespec sample_time;
                        ::clock_gettime(CLOCK_REALTIME, &sample_time);
                        scpi.execute("TRIGGER:COUNT 1");
                        const auto readings = scpi.query<std::vector<double> >("READ?");
                        if (readings.size() > scan_list.size())
                            throw KEYS::Exception("Too many readings");
                        else if (readings.size() < scan_list.size())
                            throw KEYS::Exception("Too few readings");
                        auto it = scan_list.cbegin();
                        for (const auto& reading: readings)
                            ipc.ref_data().readings[*it++] = reading;
                        ipc.ref_data().timestamp = sample_time.tv_sec;
                        logger->info("data = {} {} {}", sample_time.tv_sec, sample_time.tv_nsec, ipc.ref_data());
                    }
                    ++quantum;
                    if (quantum == nquanta)
                        quantum = 0;
                    KEYS::DAQCommand command;
                    unsigned int priority;
                    while (ipc.dequeue_command(command, priority))
                        logger->info("command = ({}, {})", command.id, command.data);
                    ::nanosleep(&delay, 0);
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
            ::nanosleep(&restart_delay, 0);
        }
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
