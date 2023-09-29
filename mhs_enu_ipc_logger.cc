#include <exception>
#include <iostream>
#include <ctime>
#include "timespec.hh"
#include "signal_exception.hh"
#include "command_line.hh"
#include "logger.hh"
#include "mhs_enu_ipc.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        const auto period = cl.get<std::time_t>("--period", 5);
        const auto device = cl.get("--device", "enu1");
        auto logger = Logger::get_logger(device, cl.get("--log-file", device + ".log"));
        MHS::IPC::ENU ipc(device);
        for (;;)
        {
            try
            {
                const struct ::timespec delay{period, 0};
                struct ::timespec timestamp;
                ::clock_gettime(CLOCK_REALTIME, &timestamp);
                for (;;)
                {
                    if (ipc.ref_data().timestamp > timestamp)
                    {
                        timestamp = ipc.ref_data().timestamp;
                        logger->info("data = {}", ipc.ref_data());
                    }
                    ::clock_nanosleep(CLOCK_REALTIME, 0, &delay, 0);
                }
            }
            catch (const Signal::Interrupt& e)
            {
                logger->warn(e.what());
                break;
            }
            const struct ::timespec restart_delay{period, 0};
            ::clock_nanosleep(CLOCK_REALTIME, 0, &restart_delay, 0);
        }
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
