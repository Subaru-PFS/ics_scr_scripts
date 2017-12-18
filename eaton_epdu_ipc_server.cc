#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <cstddef>
#include <ctime>

#include "eaton_epdu_ipc.hh"

#include "signal_exception.hh"
#include "socket_exception.hh"
#include "command_line.hh"
#include "ini_parser.hh"
#include "eaton_exception.hh"
#include "eaton_epdu.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        // System configuration
        std::unique_ptr<IniParser> system_ini(
            new IniParser(cl.get("--configuration", "system.ini").c_str()));
        const auto period = cl.get<std::time_t>("--period", 5);
        const auto device = cl.get("--device", "eaton1");
        const auto address = system_ini->get<std::string>(device, "address");
        const auto port = system_ini->get<std::string>(device, "port");
        // System configuration file is no longer needed
        system_ini.reset();
        Eaton::EPDUIPC ipc(device);
        for (;;)
        {
            try
            {
                Eaton::EPDU<16> epdu(address, port);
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
                        auto states = epdu.get_state();
                        for (auto& state: ipc.ref_data().states)
                        {
                            state = states & 1;
                            states >>= 1;
                        }
                        ipc.ref_data().timestamp = sample_time.tv_sec;
                        std::cerr << sample_time.tv_sec << ' ' << sample_time.tv_nsec << ' ';
                        for (const auto& state: ipc.ref_data().states)
                            std::cerr << (state ? '1' : '0');
                        std::cerr << std::endl;
                    }
                    ++quantum;
                    if (quantum == nquanta)
                        quantum = 0;
                    Eaton::EPDUCommand command;
                    unsigned int priority;
                    while (ipc.dequeue_command(command, priority))
                    {
                        std::cerr << "command = (" << command.id << ", " << command.data1 << ", " << command.data2 << ")" << std::endl;
                        if (command.id == Eaton::EPDUCommandId::SET_STATE)
                            epdu.set_state(command.data1, !!command.data2);
                        else if (command.id == Eaton::EPDUCommandId::TURN_ON)
                            epdu.turn_on(command.data1);
                        else if (command.id == Eaton::EPDUCommandId::TURN_OFF)
                            epdu.turn_off(command.data1);
                    }
                    ::nanosleep(&delay, 0);
                }
            }
            catch (const Eaton::Exception& e)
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
