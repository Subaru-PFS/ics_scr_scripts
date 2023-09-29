#include <exception>
#include <iostream>
#include <string>
#include <cstddef>
#include <ctime>
#include "boost/circular_buffer.hpp"
#include "yaml-cpp/yaml.h"
#include "timespec.hh"
#include "signal_exception.hh"
#include "command_line.hh"
#include "logger.hh"
#include "etn_pdu_ipc.hh"
#include "smc_hrz_ipc.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        const auto config = YAML::LoadFile(cl.get("--config-file", "system_config.yml"));
        const auto etn2_device = cl.get<std::string>("--etn2-device", "etn2");
        const auto smc1_device = cl.get<std::string>("--smc1-device", "smc1");
        const auto smc1_timeout = cl.get<std::time_t>("--smc1-timeout", 90);
        const auto period = cl.get<std::time_t>("--period", 1);
        auto logger = Logger::get_logger("sps_supervisor", cl.get("--log-file", "sps_supervisor.log"));
        const auto smc1_supply_valve_power_channel = config["sps"]["smc"]["supply_valve_power"]["channel"].as<std::size_t>();
        const auto smc1_return_valve_power_channel = config["sps"]["smc"]["return_valve_power"]["channel"].as<std::size_t>();
        ETN::PDUIPC etn2(etn2_device);
        SMC::IPC::HRZ smc1(smc1_device);
        for (;;)
        {
            try
            {
                enum struct smc_run_state {STOP, RUN, INDETERMINATE};
                boost::circular_buffer<smc_run_state> smc1_run_state(2);
                smc1_run_state.push_front(smc_run_state::INDETERMINATE);
                __BeginSignalExceptionTryContext1(SIGINT)
                for (;;)
                {
                    struct ::timespec timestamp;
                    ::clock_gettime(CLOCK_REALTIME, &timestamp);
                    if (timestamp - smc1.ref_data().timestamp >= smc1_timeout)
                        smc1_run_state.push_front(smc_run_state::INDETERMINATE);
                    else
                        smc1_run_state.push_front(smc1.ref_data().registers[0x0004] & 0x0001 ? smc_run_state::RUN : smc_run_state::STOP);
                    //
                    // V - valve state (C: closed, O: open)
                    // N - chiller state (S: stopped, R: running, ?: unavailable)
                    // P - previous chiller state (S: stopped, R: running, ?: unavailable)
                    // A - action (C: close, O: open, W: warn)
                    //
                    // =======  =======  =======  =======  =======  =======
                    // V N P A  V N P A  V N P A  V N P A  V N P A  V N P A
                    // -------  -------  -------  -------  -------  -------
                    // C S S    C R S O  C ? S    O S S W  O R S    O ? S W
                    // C S R    C R R W  C ? R    O S R C  O R R    O ? R C
                    // C S ?    C R ? O  C ? ?    O S ? C  O R ?    O ? ? W
                    // -------  -------  -------  -------  -------  -------
                    //
                    if (smc1_run_state[0] == smc_run_state::STOP || smc1_run_state[0] == smc_run_state::INDETERMINATE)
                    {
                        if (smc1_run_state[1] == smc_run_state::RUN || smc1_run_state[0] == smc_run_state::STOP && smc1_run_state[1] == smc_run_state::INDETERMINATE)
                        {
                            for (const auto channel: {smc1_supply_valve_power_channel, smc1_return_valve_power_channel})
                                if (etn2.ref_data().states[channel - 1])
                                {
                                    logger->info("SMC1: {}, ETN2 outlet #{}: on --> off", smc1_run_state[0] == smc_run_state::STOP ? "stop" : "unavailable", channel);
                                    const unsigned int priority = 0;
                                    etn2.enqueue_command(ETN::PDUCommand{ETN::PDUCommandId::TURN_OFF, channel, 0}, priority);
                                }
                        }
                        else
                        {
                            for (const auto channel: {smc1_supply_valve_power_channel, smc1_return_valve_power_channel})
                                if (etn2.ref_data().states[channel - 1])
                                    logger->warn("SMC1: {}, ETN2 outlet #{}: on", smc1_run_state[0] == smc_run_state::STOP ? "stop" : "unavailable", channel);
                        }
                    }
                    else
                    {
                        if (smc1_run_state[1] == smc_run_state::STOP || smc1_run_state[1] == smc_run_state::INDETERMINATE)
                        {
                            for (const auto channel: {smc1_supply_valve_power_channel, smc1_return_valve_power_channel})
                                if (!etn2.ref_data().states[channel - 1])
                                {
                                    logger->info("SMC1: run, ETN2 outlet #{}: off --> on", channel);
                                    const unsigned int priority = 0;
                                    etn2.enqueue_command(ETN::PDUCommand{ETN::PDUCommandId::TURN_ON, channel, 0}, priority);
                                }
                        }
                        else
                        {
                            for (const auto channel: {smc1_supply_valve_power_channel, smc1_return_valve_power_channel})
                                if (!etn2.ref_data().states[channel - 1])
                                    logger->warn("SMC1: run, ETN2 outlet #{}: off", channel);
                        }
                    }
                    const struct ::timespec delay = {period, 0};
                    ::clock_nanosleep(CLOCK_REALTIME, 0, &delay, 0);
                }
            }
            catch (const Signal::Interrupt& e)
            {
                logger->warn(e.what());
                break;
            }
            catch (const std::exception& e)
            {
                logger->error(e.what());
            }
            const struct ::timespec restart_delay = {period, 0};
            ::clock_nanosleep(CLOCK_REALTIME, 0, &restart_delay, 0);
        }
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
