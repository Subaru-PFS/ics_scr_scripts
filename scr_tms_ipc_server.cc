#include <algorithm>
#include <array>
#include <exception>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
#include <ctime>
#include "boost/algorithm/string.hpp"
#include "command_line.hh"
#include "signal_exception.hh"
#include "logger.hh"

#include "keys_34972a_34901a_ipc.hh"
#include "scr_tms_ipc.hh"

template<>
inline std::array<double, 20>
CommandLine::get(const std::string& key, const std::array<double, 20>& values0) const
{
    const auto tokens_ = get<std::string>(key, "");
    if (tokens_.size() == 0)
        return values0;
    std::vector<std::string> tokens;
    boost::split(tokens, tokens_, boost::is_any_of(","));
    if (tokens.size() != values0.size())
        return values0;
    std::array<double, 20> values;
    auto p = values.begin();
    for (const auto& token: tokens)
        try
        {
            *p++ = std::stod(token);
        }
        catch (const std::invalid_argument&)
        {
            return values0;
        }
        catch (const std::out_of_range&)
        {
            return values0;
        }
    return values;
}

int
main(int argc, char** argv)
{
    const CommandLine cl(argc, argv);
    try
    {
        const auto keys_device = cl.get("--keys-device", "keys3");
        const auto temperature_weights = cl.get<std::array<double, 20> >("--temperature-weights", { 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.0, 0.0, 0.0, 0.0 });
        auto logger = Logger::get_logger("scr_tms", cl.get("--log-file", "scr_tms.log"));
        KEYS::DAQIPC keys(keys_device);
        SCR::TMSIPC tms("tms");
        std::copy(temperature_weights.begin(), temperature_weights.end(), tms.ref_data().temperature_weights);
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
