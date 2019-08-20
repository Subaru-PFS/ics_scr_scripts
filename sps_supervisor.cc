#include <exception>
#include <iostream>
#include <string>
#include <cstddef>
#include <ctime>
#include "boost/circular_buffer.hpp"
#include "boost/logic/tribool.hpp"
#include "yaml-cpp/yaml.h"
#include "timespec.hh"
#include "signal_exception.hh"
#include "command_line.hh"
#include "logger.hh"
#include "etn_pdu_ipc.hh"
//#include "keys_34972a_34901a_ipc.hh"
#include "smc_hrz_ipc.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        const auto config = YAML::LoadFile(cl.get("--config-file", "system_config.yml"));
        const auto etn1_device = cl.get<std::string>("--etn1-device", "etn1");
        const auto etn2_device = cl.get<std::string>("--etn2-device", "etn2");
        //const auto keys1_device = cl.get<std::string>("--keys1-device", "keys1");
        //const auto keys2_device = cl.get<std::string>("--keys2-device", "keys2");
        //const auto keys3_device = cl.get<std::string>("--keys3-device", "keys3");
        const auto smc1_device = cl.get<std::string>("--smc1-device", "smc1");
        const auto smc1_timeout = cl.get<std::time_t>("--smc1-timeout", 90);
        const auto period = cl.get<std::time_t>("--period", 1);
        auto logger = Logger::get_logger("sps_supervisor", cl.get("--log-file", "sps_supervisor.log"));
        const auto smc1_supply_valve_power_channel = config["sps"]["smc"]["supply_valve_power"]["channel"].as<std::size_t>();
        const auto smc1_return_valve_power_channel = config["sps"]["smc"]["return_valve_power"]["channel"].as<std::size_t>();
        ETN::PDUIPC etn1(etn1_device);
        ETN::PDUIPC etn2(etn2_device);
        //KEYS::DAQIPC keys1(keys1_device);
        //KEYS::DAQIPC keys2(keys2_device);
        //KEYS::DAQIPC keys3(keys3_device);
        SMC::HRZIPC smc1(smc1_device);
        for (;;)
        {
            try
            {
                boost::circular_buffer<boost::tribool> smc1_run_state(2);
                smc1_run_state.push_front(boost::indeterminate);
                __BeginSignalExceptionTryContext1(SIGINT)
                for (;;)
                {
                    struct ::timespec timestamp;
                    ::clock_gettime(CLOCK_REALTIME, &timestamp);
                    if (timestamp - smc1.ref_data().timestamp >= smc1_timeout)
                        smc1_run_state.push_front(boost::indeterminate);
                    else
                        smc1_run_state.push_front(smc1.ref_data().registers[0x0004] & 0x0001);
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
                    if (!smc1_run_state[0] || boost::indeterminate(smc1_run_state[0]))
                    {
                        if (smc1_run_state[1] || !smc1_run_state[0] && boost::indeterminate(smc1_run_state[1]))
                        {
                            for (const auto channel: {smc1_supply_valve_power_channel, smc1_return_valve_power_channel})
                                if (etn2.ref_data().states[channel - 1])
                                {
                                    logger->info("SMC1: {}, ETN2 outlet #{}: on --> off", !smc1_run_state[0] ? "stop" : "unavailable", channel);
                                    const ETN::PDUCommand command = {ETN::PDUCommandId::TURN_OFF, channel, 0};
                                    const unsigned int priority = 0;
                                    etn2.enqueue_command(command, priority);
                                }
                        }
                        else
                        {
                            for (const auto channel: {smc1_supply_valve_power_channel, smc1_return_valve_power_channel})
                                if (etn2.ref_data().states[channel - 1])
                                    logger->warn("SMC1: {}, ETN2 outlet #{}: on", !smc1_run_state[0] ? "stop" : "unavailable", channel);
                        }
                    }
                    else
                    {
                        if (!smc1_run_state[1] || boost::indeterminate(smc1_run_state[1]))
                        {
                            for (const auto channel: {smc1_supply_valve_power_channel, smc1_return_valve_power_channel})
                                if (!etn2.ref_data().states[channel - 1])
                                {
                                    logger->info("SMC1: run, ETN2 outlet #{}: off --> on", channel);
                                    const ETN::PDUCommand command = {ETN::PDUCommandId::TURN_ON, channel, 0};
                                    const unsigned int priority = 0;
                                    etn2.enqueue_command(command, priority);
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
                    ::nanosleep(&delay, 0);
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
            ::nanosleep(&restart_delay, 0);
        }
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
