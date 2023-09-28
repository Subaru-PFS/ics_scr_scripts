#include <algorithm>
#include <array>
#include <exception>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <ctime>
#include "boost/algorithm/string.hpp"
#include "boost/circular_buffer.hpp"
#include "command_line.hh"
#include "signal_exception.hh"
#include "logger.hh"

#include "keys_34972a_34901a_ipc.hh"
#include "smc_hrz_ipc.hh"
#include "scr_tcs_ipc.hh"

#include "pid_controller.hh"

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
        const auto smc_device = cl.get("--smc-device", "smc2");
        const auto tcs_device = cl.get("--tcs-device", "tcs");
        auto process_value_weights = cl.get<std::array<double, 20> >("--process-value-weights", { 0.0, 0.0, 0.0, 0.0, 1.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.0, 0.0, 0.0, 0.0 });
        auto logger = Logger::get_logger(tcs_device, cl.get("--log-file", tcs_device + ".log"));
        KEYS::IPC::DAQ keys(keys_device);
        SMC::HRZIPC smc(smc_device);
        SCR::TCSIPC tcs(tcs_device);
        PIDController pidc;
        pidc.setpoint_value(cl.get("--target-temperature", 4.0));
        pidc.offset_value(cl.get("--offset-temperature", 0.0));
        pidc.proportional_gain(cl.get("--proportional-gain", 7.41));
        pidc.integral_gain(cl.get("--integral-gain", 0.0128));
        pidc.derivative_gain(cl.get("--derivative-gain", 0.0));
        pidc.integral_limit(cl.get("--integral-limit", 6.0));
        pidc.control_lower_limit(cl.get("--control-lower-limit", -2.0));
        pidc.control_upper_limit(cl.get("--control-upper-limit", 10.0));
        pidc.error_deadband(cl.get("--error-deadband", 0.05));
        pidc.error_transition_band(cl.get("--error-transition-band", 0.05));
        auto sampling_interval = cl.get<std::time_t>("--period", 5);
        auto system_state = SCR::TCSStateId::OPEN_LOOP;
        boost::circular_buffer<std::int16_t> control_ivalue(2);
        tcs.ref_data().setpoint_value = pidc.setpoint_value();
        tcs.ref_data().offset_value = pidc.offset_value();
        tcs.ref_data().proportional_gain = pidc.proportional_gain();
        tcs.ref_data().integral_gain = pidc.integral_gain();
        tcs.ref_data().derivative_gain = pidc.derivative_gain();
        tcs.ref_data().integral_limit = pidc.integral_limit();
        tcs.ref_data().control_lower_limit = pidc.control_lower_limit();
        tcs.ref_data().control_upper_limit = pidc.control_upper_limit();
        tcs.ref_data().error_deadband = pidc.error_deadband();
        tcs.ref_data().error_transition_band = pidc.error_transition_band();
        tcs.ref_data().sampling_interval = sampling_interval;
        tcs.ref_data().system_state = system_state;
        std::copy(process_value_weights.begin(), process_value_weights.end(), tcs.ref_data().process_value_weights);
        for (;;)
        {
            try
            {
                __BeginSignalExceptionTryContext1(SIGINT)
                std::size_t quantum = 0;
                for (;;)
                {
                    struct ::timespec delay = { 0, sampling_interval > 0 ? 100000000 : 0 };
                    std::size_t nquanta = sampling_interval > 0 ? 10 * sampling_interval : 1;
                    if (quantum % 50 == 0) // at least every 5000 ms
                    {
                        struct ::timespec timestamp;
                        ::clock_gettime(CLOCK_REALTIME, &timestamp);
                        const auto divisor = std::accumulate(tcs.ref_data().process_value_weights, tcs.ref_data().process_value_weights + 20, 0.0);
                        const auto process_value = divisor == 0.0
                            ? std::accumulate(keys.ref_data().readings, keys.ref_data().readings + 20, 0.0) / 20.0
                            : std::inner_product(keys.ref_data().readings, keys.ref_data().readings + 20, tcs.ref_data().process_value_weights, 0.0) / divisor;
                        if (quantum == 0)
                        {
                            if (system_state == SCR::TCSStateId::CLOSED_LOOP)
                            {
                                pidc.process_value(process_value, timestamp);
                                tcs.ref_data().process_value = process_value;
                                tcs.ref_data().control_value = pidc.control_value();
                                tcs.ref_data().timestamp = timestamp;
                                logger->info("data = {}", tcs.ref_data());
                                control_ivalue.push_front(static_cast<std::int16_t>(std::round(1e1 * pidc.control_value())));
                                if (control_ivalue.size() < 2 || control_ivalue[0] != control_ivalue[1])
                                {
                                    const SMC::HRZCommand command = { SMC::HRZCommandId::SET_TEMPERATURE, control_ivalue[0] };
                                    const unsigned int priority = 0;
                                    smc.enqueue_command(command, priority);
                                    if (control_ivalue.size() == 2)
                                        logger->info("setpoint_value = {} -> {}", control_ivalue[1], control_ivalue[0]);
                                    else
                                        logger->info("setpoint_value = {}", control_ivalue[0]);
                                }
                            }
                            else if (system_state == SCR::TCSStateId::OPEN_LOOP)
                            {
                                pidc.integral_tracking(1e-1 * static_cast<std::int16_t>(smc.ref_data().registers[11]), process_value);
                                tcs.ref_data().process_value = process_value;
                                tcs.ref_data().control_value = pidc.control_value();
                                tcs.ref_data().timestamp = timestamp;
                                logger->info("data = {}", tcs.ref_data());
                                control_ivalue.clear();
                            }
                        }
                        else
                        {
                            tcs.ref_data().process_value = process_value;
                            tcs.ref_data().timestamp = timestamp;
                            logger->info("data = {}", tcs.ref_data());
                        }
                    }
                    ++quantum;
                    if (quantum >= nquanta)
                        quantum = 0;
                    SCR::TCSCommand command;
                    unsigned int priority;
                    while (tcs.dequeue_command(command, priority))
                    {
                        logger->info("command = {}", command);
                        if (command.id == SCR::TCSCommandId::SETPOINT_VALUE)
                        {
                            tcs.ref_data().setpoint_value = command.data;
                            pidc.setpoint_value(command.data);
                        }
                        else if (command.id == SCR::TCSCommandId::OFFSET_VALUE)
                        {
                            tcs.ref_data().offset_value = command.data;
                            pidc.offset_value(command.data);
                        }
                        else if (command.id == SCR::TCSCommandId::PROPORTIONAL_GAIN)
                        {
                            tcs.ref_data().proportional_gain = command.data;
                            pidc.proportional_gain(command.data);
                        }
                        else if (command.id == SCR::TCSCommandId::INTEGRAL_GAIN)
                        {
                            tcs.ref_data().integral_gain = command.data;
                            pidc.integral_gain(command.data);
                        }
                        else if (command.id == SCR::TCSCommandId::DERIVATIVE_GAIN)
                        {
                            tcs.ref_data().derivative_gain = command.data;
                            pidc.derivative_gain(command.data);
                        }
                        else if (command.id == SCR::TCSCommandId::INTEGRAL_LIMIT)
                        {
                            tcs.ref_data().integral_limit = command.data;
                            pidc.integral_limit(command.data);
                        }
                        else if (command.id == SCR::TCSCommandId::CONTROL_LOWER_LIMIT)
                        {
                            tcs.ref_data().control_lower_limit = command.data;
                            pidc.control_lower_limit(command.data);
                        }
                        else if (command.id == SCR::TCSCommandId::CONTROL_UPPER_LIMIT)
                        {
                            tcs.ref_data().control_upper_limit = command.data;
                            pidc.control_upper_limit(command.data);
                        }
                        else if (command.id == SCR::TCSCommandId::ERROR_DEADBAND)
                        {
                            tcs.ref_data().error_deadband = command.data;
                            pidc.error_deadband(command.data);
                        }
                        else if (command.id == SCR::TCSCommandId::ERROR_TRANSITION_BAND)
                        {
                            tcs.ref_data().error_transition_band = command.data;
                            pidc.error_transition_band(command.data);
                        }
                        else if (command.id == SCR::TCSCommandId::SAMPLING_INTERVAL)
                        {
                            tcs.ref_data().sampling_interval = command.idata;
                            sampling_interval = command.idata;
                        }
                        else if (command.id == SCR::TCSCommandId::RUN_START)
                        {
                            tcs.ref_data().system_state = system_state = SCR::TCSStateId::CLOSED_LOOP;
#if 0
                            const SMC::HRZCommand command = { SMC::HRZCommandId::RUN_START, 0 };
                            const unsigned int priority = 0;
                            smc.enqueue_command(command, priority);
#endif
                        }
                        else if (command.id == SCR::TCSCommandId::RUN_STOP)
                        {
                            tcs.ref_data().system_state = system_state = SCR::TCSStateId::OPEN_LOOP;
#if 0
                            const SMC::HRZCommand command = { SMC::HRZCommandId::RUN_STOP, 0 };
                            const unsigned int priority = 0;
                            smc.enqueue_command(command, priority);
#endif
                        }
                        else if (command.id == SCR::TCSCommandId::PROCESS_VALUE_WEIGHT)
                        {
                            tcs.ref_data().process_value_weights[command.idata - 1] = command.data;
                            process_value_weights[command.idata - 1] = command.data;
                        }
                    }
                    ::clock_nanosleep(CLOCK_REALTIME, 0, &delay, 0);
                }
            }
            catch (const Signal::Interrupt& e)
            {
                logger->warn(e.what());
                break;
            }
            const struct ::timespec restart_delay = { sampling_interval, 0 };
            ::clock_nanosleep(CLOCK_REALTIME, 0, &restart_delay, 0);
        }
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
