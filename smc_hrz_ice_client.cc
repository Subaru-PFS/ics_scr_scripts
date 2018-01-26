#include <exception>
#include <iostream>
#include <ctime>

#include "Ice/Ice.h"
#include "smc_hrz_ice.hh"

#include "signal_exception.hh"
#include "command_line.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        const auto period = cl.get<std::time_t>("--period", 5);
        const auto host = cl.get("--host", "localhost");
        const auto port = cl.get("--port", "55514");
        Ice::CommunicatorHolder communicator(argc, argv);
        auto base = communicator->stringToProxy(("HRZThermoChiller:default -h " + host + " -p " + port).c_str());
#if 0
        auto proxy = Ice::checkedCast<SMC::HRZThermoChillerIcePrx>(base);
        if (!proxy)
            throw std::runtime_error("Invalid proxy");
#endif
        auto proxy = Ice::uncheckedCast<SMC::HRZThermoChillerIcePrx>(base);
        for (;;)
        {
            try
            {
                __BeginSignalExceptionTryContext1(SIGINT)
                for (;;)
                {
                    struct ::timespec t;
                    ::clock_gettime(CLOCK_REALTIME, &t);
                    const auto registers = proxy->read_registers(0x0000, 12);
                    std::cerr << t.tv_sec << ' ' << t.tv_nsec
                              << ' ' << registers[0x0000] << ' ' << registers[0x0001]
                              << ' ' << registers[0x0002] << ' ' << registers[0x0003]
                              << ' ' << registers[0x0004] << ' ' << registers[0x0005]
                              << ' ' << registers[0x0006] << ' ' << registers[0x000b]
                              << ' ' << registers[0x000c] << ' ' << registers[0x000d] << std::endl;
                    const struct ::timespec delay = { period > 0 ? period - 1 : 0, period > 0 ? 800000000 : 0 };
                    ::nanosleep(&delay, 0);
                }
            }
            catch (const Ice::Exception& e)
            {
                std::cerr << e << std::endl;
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
    catch (const Ice::Exception& e)
    {
        std::cerr << e << std::endl;
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
