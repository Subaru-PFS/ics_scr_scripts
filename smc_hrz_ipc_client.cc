#include <exception>
#include <iostream>
#include <ctime>

#include "smc_hrz_ipc.hh"

#include "signal_exception.hh"
#include "command_line.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        const auto period = cl.get<std::time_t>("--period", 5);
        const auto device = cl.get("--device", "smc1");
        SMC::HRZIPC ipc(device.c_str());
        for (;;)
        {
            try
            {
                __BeginSignalExceptionTryContext1(SIGINT)
                for (;;)
                {
                    struct ::timespec t;
                    ::clock_gettime(CLOCK_REALTIME, &t);
                    SMC::HRZCommand command = { SMC::HRZCommandId::SET_TEMPERATURE, 100 };
                    const unsigned int priority = 0;
                    ipc.enqueue_command(command, priority);
                    std::cerr << t.tv_sec << ' ' << t.tv_nsec
                              << ' ' << ipc.ref_data().registers[0x0000]
                              << ' ' << ipc.ref_data().registers[0x0001]
                              << ' ' << ipc.ref_data().registers[0x0002]
                              << ' ' << ipc.ref_data().registers[0x0003]
                              << ' ' << ipc.ref_data().registers[0x0004]
                              << ' ' << ipc.ref_data().registers[0x0005]
                              << ' ' << ipc.ref_data().registers[0x0006]
                              << ' ' << ipc.ref_data().registers[0x000b]
                              << ' ' << ipc.ref_data().registers[0x000c]
                              << ' ' << ipc.ref_data().registers[0x000d]
                              << std::endl;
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
