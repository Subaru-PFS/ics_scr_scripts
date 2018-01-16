#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <tuple>
#include <vector>
#include <cstddef>
#include <ctime>

#include "aa_actuated_valve_ipc.hh"

#include "signal_exception.hh"
#include "socket_exception.hh"
#include "command_line.hh"
#include "ini_parser.hh"
#include "logger.hh"
#include "etn_exception.hh"
#include "keys_exception.hh"
#include "aa_actuated_valve.hh"

inline std::ostream&
operator<<(std::ostream& os, const AA::ActuatedValveData& data)
{
    for (const auto& state: data.states)
        if (&state == &data.states[0])
            os << state;
        else
            os << ' ' << state;
    return os;
}

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        // System configuration
        std::unique_ptr<IniParser> ini(
            new IniParser(cl.get("--configuration", "system.ini")));
        const auto period = cl.get<std::time_t>("--period", 5);
        const auto device = cl.get("--device", "etn1");
        const auto address = cl.get("--address", ini->get<std::string>(device, "address"));
        const auto port = cl.get("--port", ini->get<std::string>(device, "port"));
        auto logger = Logger::get_logger(device, cl.get("--log-file", device + ".log"));
        // System configuration file is no longer needed
        ini.reset();
        AA::ActuatedValveIPC ipc(device);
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
                        struct ::timespec sample_time;
                        ::clock_gettime(CLOCK_REALTIME, &sample_time);
                        std::vector<std::tuple<bool, bool> > states;
                        for (std::size_t valve = 1; valve <= 8; ++valve)
                        {
                            states.push_back(av.get_state(valve));
                            ipc.ref_data().states[valve - 1] = static_cast<std::int32_t>(std::get<0>(states.back())) | (static_cast<std::int32_t>(std::get<1>(states.back())) << 1);
                        }
                        ipc.ref_data().timestamp = sample_time.tv_sec;
                        logger->info("data = {} {} {}", sample_time.tv_sec, sample_time.tv_nsec, ipc.ref_data());
                    }
                    ++quantum;
                    if (quantum == nquanta)
                        quantum = 0;
                    AA::ActuatedValveCommand command;
                    unsigned int priority;
                    while (ipc.dequeue_command(command, priority))
                    {
                        logger->info("command = ({}, {}, {}, {})", command.id, command.data1, command.data2, command.data3);
                        if (command.id == AA::ActuatedValveCommandId::SET_VALVE_STATE)
                            av.set_valve_state(command.data1, !!command.data2);
                        else if (command.id == AA::ActuatedValveCommandId::SET_POWER_STATE)
                            av.set_power_state(command.data1, !!command.data3);
                        else if (command.id == AA::ActuatedValveCommandId::SET_STATE)
                            av.set_state(command.data1, { !!command.data2, !!command.data3 });
                    }
                    ::nanosleep(&delay, 0);
                }
            }
            catch (const ETN::Exception& e)
            {
                std::cerr << e.what() << std::endl;
            }
            catch (const KEYS::Exception& e)
            {
                std::cerr << e.what() << std::endl;
            }
            catch (const net::exception& e)
            {
                std::cerr << e.what() << std::endl;
            }
            catch (const Signal::Interrupt& e)
            {
                std::cerr << e.what() << std::endl;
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
