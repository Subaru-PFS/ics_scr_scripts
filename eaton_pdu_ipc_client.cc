#include <exception>
#include <iostream>
#include <ctime>

#include "eaton_epdu_ipc.hh"

#include "signal_exception.hh"
#include "command_line.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        const auto period = cl.get<std::time_t>("--period", 5);
        const auto device = cl.get("--device", "eaton1");
        Eaton::EPDUIPC ipc(device.c_str());
        for (;;)
        {
            try
            {
                __BeginSignalExceptionTryContext1(SIGINT)
                for (;;)
                {
                    struct ::timespec t;
                    ::clock_gettime(CLOCK_REALTIME, &t);
                    std::cerr << t.tv_sec << ' ' << t.tv_nsec << ' ';
                    for (const auto& state: ipc.ref_data().states)
                        std::cerr << state;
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
