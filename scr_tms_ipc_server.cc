#include <exception>
#include <iostream>
#include <numeric>
#include <ctime>
#include "command_line.hh"
#include "signal_exception.hh"
#include "logger.hh"

#include "keys_34972a_34901a_ipc.hh"
#include "scr_tms_ipc.hh"

int
main(int argc, char** argv)
{
    const CommandLine cl(argc, argv);
    try
    {
        const auto keys_device = cl.get("--keys-device", "keys3");
        auto logger = Logger::get_logger("scr_tms", cl.get("--log-file", "scr_tms.log"));
        KEYS::DAQIPC keys(keys_device);
        SCR::TMSIPC tms("tms");
        for (auto& weight: tms.ref_data().temperature_weights)
            weight = 1.0;
        for (;;)
        {
            try
            {
                __BeginSignalExceptionTryContext1(SIGINT)
                std::time_t last_timestamp = 0;
                for (;;)
                {
                    struct ::timespec current_timestamp;
                    ::clock_gettime(CLOCK_REALTIME, &current_timestamp);
                    if (last_timestamp != keys.ref_data().timestamp)
                    {
                        last_timestamp = keys.ref_data().timestamp;
                        const auto process_temperature
                            = std::inner_product(keys.ref_data().readings, keys.ref_data().readings + 20, tms.ref_data().temperature_weights, 0.0)
                            / std::accumulate(tms.ref_data().temperature_weights, tms.ref_data().temperature_weights + 20, 0.0);
                        tms.ref_data().process_temperature = process_temperature;
                        tms.ref_data().timestamp = current_timestamp;
                        logger->info("data = {}", tms.ref_data());
                    }
                    SCR::TMSCommand command;
                    unsigned int priority;
                    while (tms.dequeue_command(command, priority))
                    {
                        logger->info("command = {}", command);
                        if (command.id == SCR::TMSCommandId::SET_WEIGHT)
                        {
                            tms.ref_data().temperature_weights[command.idata - 1] = command.data;
                        }
                    }
                    struct ::timespec delay = { 0, 100000000 }; // 100 ms
                    ::nanosleep(&delay, 0);
                }
            }
            catch (const Signal::Interrupt& e)
            {
                logger->warn(e.what());
                break;
            }
            const struct ::timespec restart_delay = { 5, 0 };   // 5000 ms
            ::nanosleep(&restart_delay, 0);
        }
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
