#include <algorithm>
#include <array>
#include <exception>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <variant>
#include <vector>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <ctime>
#include "boost/algorithm/string.hpp"
#include "signal_exception.hh"
#include "command_line.hh"
#include "logger.hh"
#include "overload.hh"
#include "pid_controller.hh"
#include "mhs_enu_ipc.hh"
#include "scr_tcs_ipc.hh"
#include "scr_tcs1_ipc.hh"

template<>
inline std::array<double, 80>
CommandLine::get(const std::string& key, const std::array<double, 80>& values0) const
{
    const auto tokens_ = get<std::string>(key, "");
    if (tokens_.size() == 0)
        return values0;
    std::vector<std::string> tokens;
    boost::split(tokens, tokens_, boost::is_any_of(","));
    if (tokens.size() != values0.size())
        return values0;
    std::array<double, 80> values;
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
        const auto enu1_device = cl.get("--enu1-device", "enu1");
        const auto enu2_device = cl.get("--enu2-device", "enu2");
        const auto enu3_device = cl.get("--enu3-device", "enu3");
        const auto enu4_device = cl.get("--enu4-device", "enu4");
        const auto tcs1_device = cl.get("--tcs1-device", "tcs1");
        const auto tcs2_device = cl.get("--tcs2-device", "tcs");
        auto process_value_weights = cl.get<std::array<double, 80> >("--process-value-weights", {
                /*ENU1*/ 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.0,
                /*ENU2*/ 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.0,
                /*ENU3*/ 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.0,
                /*ENU4*/ 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.0
            });
        auto logger = Logger::get_logger(tcs1_device, cl.get("--log-file", tcs1_device + ".log"));
        MHS::IPC::ENU enu1(enu1_device);
        MHS::IPC::ENU enu2(enu2_device);
        MHS::IPC::ENU enu3(enu3_device);
        MHS::IPC::ENU enu4(enu4_device);
        SCR::IPC::TCS1 tcs1(tcs1_device);
        SCR::IPC::TCS tcs2(tcs2_device);
        PIDController pidc;
        pidc.setpoint_value(cl.get("--target-temperature", 4.0));
        pidc.offset_value(cl.get("--offset-temperature", 0.0));
        pidc.proportional_gain(cl.get("--proportional-gain", 1.0));
        pidc.integral_gain(cl.get("--integral-gain", 0.0));
        pidc.derivative_gain(cl.get("--derivative-gain", 0.0));
        pidc.integral_limit(cl.get("--integral-limit", 1.0));
        pidc.control_lower_limit(cl.get("--control-lower-limit", 3.0));
        pidc.control_upper_limit(cl.get("--control-upper-limit", 5.0));
        auto sampling_interval = cl.get<std::time_t>("--period", 5);
        auto system_state = SCR::IPC::TCS1::SystemState::OPEN_LOOP;
        tcs1.ref_data().setpoint_value = pidc.setpoint_value();
        tcs1.ref_data().offset_value = pidc.offset_value();
        tcs1.ref_data().proportional_gain = pidc.proportional_gain();
        tcs1.ref_data().integral_gain = pidc.integral_gain();
        tcs1.ref_data().derivative_gain = pidc.derivative_gain();
        tcs1.ref_data().integral_limit = pidc.integral_limit();
        tcs1.ref_data().control_lower_limit = pidc.control_lower_limit();
        tcs1.ref_data().control_upper_limit = pidc.control_upper_limit();
        tcs1.ref_data().sampling_interval = sampling_interval;
        tcs1.ref_data().system_state = system_state;
        std::copy(process_value_weights.begin(), process_value_weights.end(), tcs1.ref_data().process_value_weights);
        auto fsum = [](const double& a, const double& x){return std::isfinite(x) ? a + x : a;};
        auto fproduct = [](const double& x, const double& y){return x * y;};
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
                    if (quantum == 0)
                    {
                        struct ::timespec timestamp;
                        ::clock_gettime(CLOCK_REALTIME, &timestamp);
                        const auto divisor = std::accumulate(tcs1.ref_data().process_value_weights, tcs1.ref_data().process_value_weights + 80, 0.0);
                        const auto process_value = divisor == 0.0
                            ? std::accumulate(
                                enu4.ref_data().temps, enu4.ref_data().temps + 20,
                                std::accumulate(
                                    enu3.ref_data().temps, enu3.ref_data().temps + 20,
                                    std::accumulate(
                                        enu2.ref_data().temps, enu2.ref_data().temps + 20,
                                        std::accumulate(
                                            enu1.ref_data().temps, enu1.ref_data().temps + 20,
                                            0.0, fsum)))) / 80.0
                            : std::inner_product(
                                enu4.ref_data().temps, enu4.ref_data().temps + 20, tcs1.ref_data().process_value_weights + 60,
                                std::inner_product(
                                    enu3.ref_data().temps, enu3.ref_data().temps + 20, tcs1.ref_data().process_value_weights + 40,
                                    std::inner_product(
                                        enu2.ref_data().temps, enu2.ref_data().temps + 20, tcs1.ref_data().process_value_weights + 20,
                                        std::inner_product(
                                            enu1.ref_data().temps, enu1.ref_data().temps + 20, tcs1.ref_data().process_value_weights,
                                            0.0, fsum, fproduct), fsum, fproduct), fsum, fproduct), fsum, fproduct) / divisor;
                        pidc.process_value(process_value, timestamp);
                        tcs1.ref_data().process_value = process_value;
                        tcs1.ref_data().control_value = pidc.control_value();
                        tcs1.ref_data().timestamp = timestamp;
                        logger->info("data = {}", tcs1.ref_data());
                        if (system_state == SCR::IPC::TCS1::SystemState::CLOSED_LOOP)
                        {
                            tcs2.enqueue_command(SCR::IPC::TCS::SetpointValue(tcs1.ref_data().control_value));
                            logger->info("setpoint_value = {}", tcs1.ref_data().control_value);
                        }
                    }
                    ++quantum;
                    if (quantum >= nquanta)
                        quantum = 0;
                    SCR::IPC::TCS1::Command command;
                    unsigned int priority;
                    while (tcs1.dequeue_command(command, priority))
                    {
                        logger->info("command = {}", command);
                        std::visit(
                            ext::overload
                            {
                                [](const SCR::IPC::TCS1::NoOperation&)
                                {
                                    // no-op
                                },
                                [&](const SCR::IPC::TCS1::SetpointValue& command)
                                {
                                    tcs1.ref_data().setpoint_value = command.value;
                                    pidc.setpoint_value(command.value);
                                },
                                [&](const SCR::IPC::TCS1::OffsetValue& command)
                                {
                                    tcs1.ref_data().offset_value = command.value;
                                    pidc.offset_value(command.value);
                                },
                                [&](const SCR::IPC::TCS1::ProportionalGain& command)
                                {
                                    tcs1.ref_data().proportional_gain = command.value;
                                    pidc.proportional_gain(command.value);
                                },
                                [&](const SCR::IPC::TCS1::IntegralGain& command)
                                {
                                    tcs1.ref_data().integral_gain = command.value;
                                    pidc.integral_gain(command.value);
                                },
                                [&](const SCR::IPC::TCS1::DerivativeGain& command)
                                {
                                    tcs1.ref_data().derivative_gain = command.value;
                                    pidc.derivative_gain(command.value);
                                },
                                [&](const SCR::IPC::TCS1::IntegralLimit& command)
                                {
                                    tcs1.ref_data().integral_limit = command.value;
                                    pidc.integral_limit(command.value);
                                },
                                [&](const SCR::IPC::TCS1::ControlLowerLimit& command)
                                {
                                    tcs1.ref_data().control_lower_limit = command.value;
                                    pidc.control_lower_limit(command.value);
                                },
                                [&](const SCR::IPC::TCS1::ControlUpperLimit& command)
                                {
                                    tcs1.ref_data().control_upper_limit = command.value;
                                    pidc.control_upper_limit(command.value);
                                },
                                [&](const SCR::IPC::TCS1::SamplingInterval& command)
                                {
                                    tcs1.ref_data().sampling_interval = command.value;
                                    sampling_interval = command.value;
                                },
                                [&](const SCR::IPC::TCS1::RunStart&)
                                {
                                    tcs1.ref_data().system_state = system_state = SCR::IPC::TCS1::SystemState::CLOSED_LOOP;
                                },
                                [&](const SCR::IPC::TCS1::RunStop&)
                                {
                                    tcs1.ref_data().system_state = system_state = SCR::IPC::TCS1::SystemState::OPEN_LOOP;
                                },
                                [&](const SCR::IPC::TCS1::ProcessValueWeight& command)
                                {
                                    tcs1.ref_data().process_value_weights[command.index - 1] = command.value;
                                    process_value_weights[command.index - 1] = command.value;
                                }
                            },
                            command
                        );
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
