#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <cstddef>
#include <ctime>

#include "etn_pdu_ipc.hh"

#include "signal_exception.hh"
#include "socket_exception.hh"
#include "command_line.hh"
#include "ini_parser.hh"
#include "logger.hh"
#include "etn_exception.hh"
#include "etn_pdu.hh"

inline std::ostream&
operator<<(std::ostream& os, const ETN::PDUData& data)
{
    for (const auto& state: data.states)
        if (&state == &data.states[0])
            os << (state ? '1' : '0');
        else
            os << (state ? " 1" : " 0");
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
        ETN::PDUIPC ipc(device);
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
                        struct ::timespec sample_time;
                        ::clock_gettime(CLOCK_REALTIME, &sample_time);
                        auto states = pdu.get_state();
                        for (auto& state: ipc.ref_data().states)
                        {
                            state = states & 1;
                            states >>= 1;
                        }
                        ipc.ref_data().timestamp = sample_time.tv_sec;
                        logger->info("data = {} {} {}", sample_time.tv_sec, sample_time.tv_nsec, ipc.ref_data());
                    }
                    ++quantum;
                    if (quantum == nquanta)
                        quantum = 0;
                    ETN::PDUCommand command;
                    unsigned int priority;
                    while (ipc.dequeue_command(command, priority))
                    {
                        logger->info("command = ({}, {}, {})", command.id, command.data1, command.data2);
                        if (command.id == ETN::PDUCommandId::SET_STATE)
                            pdu.set_state(command.data1, !!command.data2);
                        else if (command.id == ETN::PDUCommandId::TURN_ON)
                            pdu.turn_on(command.data1);
                        else if (command.id == ETN::PDUCommandId::TURN_OFF)
                            pdu.turn_off(command.data1);
                    }
                    ::nanosleep(&delay, 0);
                }
            }
            catch (const ETN::Exception& e)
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
