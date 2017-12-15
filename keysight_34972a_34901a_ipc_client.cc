#include <exception>
#include <iostream>
#include <ctime>

#include "keysight_34972a_34901a_ipc.hh"

#include "signal_exception.hh"
#include "command_line.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        const auto period = cl.get<std::time_t>("--period", 5);
        const auto device = cl.get("--device", "keysight1");
        Keysight::DAQIPC ipc(device.c_str());
        for (;;)
        {
            try
            {
                __BeginSignalExceptionTryContext1(SIGINT)
                for (;;)
                {
                    struct ::timespec t;
                    ::clock_gettime(CLOCK_REALTIME, &t);
                    Keysight::DAQCommand command = { Keysight::DAQCommandId::TRIGGER, 0 };
                    const unsigned int priority = 0;
                    ipc.enqueue_command(command, priority);
                    std::cerr << t.tv_sec << ' ' << t.tv_nsec;
                    for (const auto& reading: ipc.ref_data().readings)
                        std::cerr << ' ' << reading;
                    std::cerr << std::endl;
                    const struct ::timespec delay = { period > 0 ? period - 1 : 0, period > 0 ? 800000000 : 0 };
                    ::nanosleep(&delay, 0);
                }
            }
            catch (const Signal::Interrupt& e)
            {
                std::cerr << e.what() << std::endl;
                break;
            }
            const struct ::timespec delay = { period > 0 ? period - 1 : 0, period > 0 ? 800000000 : 0 };
            ::nanosleep(&delay, 0);
        }
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
