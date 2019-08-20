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
        const auto etn2_device = cl.get<std::string>("--etn2-device", "etn2");
        //const auto keys1_device = cl.get<std::string>("--keys1-device", "keys1");
        //const auto keys2_device = cl.get<std::string>("--keys2-device", "keys2");
        //const auto keys3_device = cl.get<std::string>("--keys3-device", "keys3");
        const auto smc2_device = cl.get<std::string>("--smc2-device", "smc2");
        const auto smc2_timeout = cl.get<std::time_t>("--smc2-timeout", 90);
        const auto period = cl.get<std::time_t>("--period", 1);
        auto logger = Logger::get_logger("scr_supervisor", cl.get("--log-file", "scr_supervisor.log"));
        const auto smc2_supply_valve_power_channel = config["scr"]["smc"]["supply_valve_power"]["channel"].as<std::size_t>();
        const auto smc2_return_valve_power_channel = config["scr"]["smc"]["return_valve_power"]["channel"].as<std::size_t>();
        ETN::PDUIPC etn2(etn2_device);
        //KEYS::DAQIPC keys1(keys1_device);
        //KEYS::DAQIPC keys2(keys2_device);
        //KEYS::DAQIPC keys3(keys3_device);
        SMC::HRZIPC smc2(smc2_device);
        for (;;)
        {
            try
            {
                boost::circular_buffer<boost::tribool> smc2_run_state(2);
                smc2_run_state.push_front(boost::indeterminate);
                __BeginSignalExceptionTryContext1(SIGINT)
                for (;;)
                {
                    struct ::timespec timestamp;
                    ::clock_gettime(CLOCK_REALTIME, &timestamp);
                    if (timestamp - smc2.ref_data().timestamp >= smc2_timeout)
                        smc2_run_state.push_front(boost::indeterminate);
                    else
                        smc2_run_state.push_front(smc2.ref_data().registers[0x0004] & 0x0001);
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
                    if (!smc2_run_state[0] || boost::indeterminate(smc2_run_state[0]))
                    {
                        if (smc2_run_state[1] || !smc2_run_state[0] && boost::indeterminate(smc2_run_state[1]))
                        {
                            for (const auto channel: {smc2_supply_valve_power_channel, smc2_return_valve_power_channel})
                                if (etn2.ref_data().states[channel - 1])
                                {
                                    logger->info("SMC2: {}, ETN2 outlet #{}: on --> off", !smc2_run_state[0] ? "stop" : "unavailable", channel);
                                    const ETN::PDUCommand command = {ETN::PDUCommandId::TURN_OFF, channel, 0};
                                    const unsigned int priority = 0;
                                    etn2.enqueue_command(command, priority);
                                }
                        }
                        else
                        {
                            for (const auto channel: {smc2_supply_valve_power_channel, smc2_return_valve_power_channel})
                                if (etn2.ref_data().states[channel - 1])
                                    logger->warn("SMC2: {}, ETN2 outlet #{}: on", !smc2_run_state[0] ? "stop" : "unavailable", channel);
                        }
                    }
                    else
                    {
                        if (!smc2_run_state[1] || boost::indeterminate(smc2_run_state[1]))
                        {
                            for (const auto channel: {smc2_supply_valve_power_channel, smc2_return_valve_power_channel})
                                if (!etn2.ref_data().states[channel - 1])
                                {
                                    logger->info("SMC2: run, ETN2 outlet #{}: off --> on", channel);
                                    const ETN::PDUCommand command = {ETN::PDUCommandId::TURN_ON, channel, 0};
                                    const unsigned int priority = 0;
                                    etn2.enqueue_command(command, priority);
                                }
                        }
                        else
                        {
                            for (const auto channel: {smc2_supply_valve_power_channel, smc2_return_valve_power_channel})
                                if (!etn2.ref_data().states[channel - 1])
                                    logger->warn("SMC2: run, ETN2 outlet #{}: off", channel);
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
