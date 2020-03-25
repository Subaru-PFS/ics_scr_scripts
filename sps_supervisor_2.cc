#include <exception>
#include <iostream>
#include <string>
#include <cstddef>
#include <ctime>
#include "yaml-cpp/yaml.h"
#include "timespec.hh"
#include "signal_exception.hh"
#include "command_line.hh"
#include "logger.hh"
#include "etn_pdu_ipc.hh"
#include "keys_34972a_34901a_ipc.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        const auto config = YAML::LoadFile(cl.get("--config-file", "system_config.yml"));
        const auto etn1_device = cl.get<std::string>("--etn1-device", "etn1");
        const auto etn2_device = cl.get<std::string>("--etn2-device", "etn2");
        const auto keys1_device = cl.get<std::string>("--keys1-device", "keys1");
        const auto keys2_device = cl.get<std::string>("--keys2-device", "keys2");
        const auto flow_rate_threshold = cl.get<double>("--flow-rate-threshold", 4.0);
        const auto period = cl.get<std::time_t>("--period", 1);
        auto logger = Logger::get_logger("sps_supervisor_2", cl.get("--log-file", "sps_supervisor_2.log"));
        const auto sps_manifold_intake_valve_direction_channel = config["sps"]["manifold"]["intake_valve_direction"]["channel"].as<std::size_t>();
        const auto sps_manifold_intake_valve_power_channel = config["sps"]["manifold"]["intake_valve_power"]["channel"].as<std::size_t>();
        const auto sps_manifold_intake_valve_ccw_limit_channel = config["sps"]["manifold"]["intake_valve_ccw_limit"]["channel"].as<std::size_t>();
        const auto sps_manifold_intake_valve_cw_limit_channel = config["sps"]["manifold"]["intake_valve_cw_limit"]["channel"].as<std::size_t>();
        const auto sps_manifold_output_valve_direction_channel = config["sps"]["manifold"]["output_valve_direction"]["channel"].as<std::size_t>();
        const auto sps_manifold_output_valve_power_channel = config["sps"]["manifold"]["output_valve_power"]["channel"].as<std::size_t>();
        const auto sps_manifold_output_valve_ccw_limit_channel = config["sps"]["manifold"]["output_valve_ccw_limit"]["channel"].as<std::size_t>();
        const auto sps_manifold_output_valve_cw_limit_channel = config["sps"]["manifold"]["output_valve_cw_limit"]["channel"].as<std::size_t>();
        const auto sps_backup_pump_power_channel = config["sps"]["backup"]["pump_power"]["channel"].as<std::size_t>();
        const auto sps_backup_heat_exchanger_1_power_channel = config["sps"]["backup"]["heat_exchanger_1_power"]["channel"].as<std::size_t>();
        const auto sps_backup_heat_exchanger_2_power_channel = config["sps"]["backup"]["heat_exchanger_2_power"]["channel"].as<std::size_t>();
        const auto sps_manifold_supply_1_flow_rate_channel = config["sps"]["manifold"]["supply_1_flow_rate"]["channel"].as<std::size_t>();
        const auto sps_manifold_supply_2_flow_rate_channel = config["sps"]["manifold"]["supply_2_flow_rate"]["channel"].as<std::size_t>();
        const auto sps_manifold_supply_3_flow_rate_channel = config["sps"]["manifold"]["supply_3_flow_rate"]["channel"].as<std::size_t>();
        const auto sps_manifold_supply_4_flow_rate_channel = config["sps"]["manifold"]["supply_4_flow_rate"]["channel"].as<std::size_t>();
        ETN::PDUIPC etn1(etn1_device);
        ETN::PDUIPC etn2(etn2_device);
        KEYS::DAQIPC keys1(keys1_device);
        KEYS::DAQIPC keys2(keys2_device);
        for (;;)
        {
            try
            {
                enum struct system_state {UNARMED, ARMED, ENGAGED} system_state = system_state::UNARMED;
                enum struct valve_state {NORMAL, INDETERMINATE, BACKUP} valve_state = valve_state::NORMAL;
                enum struct pump_state {OFF, ON} pump_state = pump_state::OFF;
                enum struct heat_exchanger_state {OFF, ON} heat_exchanger_state = heat_exchanger_state::OFF;
                __BeginSignalExceptionTryContext1(SIGINT)
                for (;;)
                {
                    struct ::timespec timestamp;
                    ::clock_gettime(CLOCK_REALTIME, &timestamp);
                    if (system_state == system_state::UNARMED)
                    {
                        if (keys2.ref_data().readings[sps_manifold_supply_1_flow_rate_channel - 1]
                            + keys2.ref_data().readings[sps_manifold_supply_2_flow_rate_channel - 1]
                            + keys2.ref_data().readings[sps_manifold_supply_3_flow_rate_channel - 1]
                            + keys2.ref_data().readings[sps_manifold_supply_4_flow_rate_channel - 1] >= flow_rate_threshold)
                        {
                            logger->info("system_state: UNARMED --> ARMED");
                            system_state = system_state::ARMED;
                        }
                    }
                    if (system_state == system_state::ARMED)
                    {
                        if (keys2.ref_data().readings[sps_manifold_supply_1_flow_rate_channel - 1]
                            + keys2.ref_data().readings[sps_manifold_supply_2_flow_rate_channel - 1]
                            + keys2.ref_data().readings[sps_manifold_supply_3_flow_rate_channel - 1]
                            + keys2.ref_data().readings[sps_manifold_supply_4_flow_rate_channel - 1] < flow_rate_threshold)
                        {
                            logger->warn("system_state: ARMED --> ENGAGED");
                            system_state = system_state::ENGAGED;
                        }
                    }
                    if (system_state == system_state::ENGAGED)
                    {
                        if (valve_state == valve_state::NORMAL)
                        {
                            const unsigned int priority = 0;
                            etn1.enqueue_command(ETN::PDUCommand{ETN::PDUCommandId::TURN_ON, sps_manifold_intake_valve_direction_channel, 0}, priority);
                            etn1.enqueue_command(ETN::PDUCommand{ETN::PDUCommandId::TURN_ON, sps_manifold_intake_valve_power_channel, 0}, priority);
                            etn1.enqueue_command(ETN::PDUCommand{ETN::PDUCommandId::TURN_ON, sps_manifold_output_valve_direction_channel, 0}, priority);
                            etn1.enqueue_command(ETN::PDUCommand{ETN::PDUCommandId::TURN_ON, sps_manifold_output_valve_power_channel, 0}, priority);
                            logger->warn("valve_state: NORMAL --> INDETERMINATE");
                            valve_state = valve_state::INDETERMINATE;
                        }
                        if (valve_state == valve_state::INDETERMINATE)
                        {
                            const auto voltage_threshold = 60.0;    // volts
                            if (keys1.ref_data().readings[sps_manifold_intake_valve_ccw_limit_channel - 1] < voltage_threshold
                                && keys1.ref_data().readings[sps_manifold_intake_valve_cw_limit_channel - 1] > voltage_threshold
                                && keys1.ref_data().readings[sps_manifold_output_valve_ccw_limit_channel - 1] < voltage_threshold
                                && keys1.ref_data().readings[sps_manifold_output_valve_cw_limit_channel - 1] > voltage_threshold)
                            {
                                logger->warn("valve_state: INDETERMINATE --> BACKUP");
                                valve_state = valve_state::BACKUP;
                            }
                            else
                            {
                                const unsigned int priority = 0;
                                keys1.enqueue_command(KEYS::DAQCommand{KEYS::DAQCommandId::TRIGGER, 0}, priority);
                            }
                        }
                        if (valve_state == valve_state::BACKUP)
                        {
                            if (pump_state == pump_state::OFF)
                            {
                                const unsigned int priority = 0;
                                etn1.enqueue_command(ETN::PDUCommand{ETN::PDUCommandId::TURN_ON, sps_backup_pump_power_channel, 0}, priority);
                                logger->warn("pump_state: OFF --> ON");
                                pump_state = pump_state::ON;
                            }
                            if (heat_exchanger_state == heat_exchanger_state::OFF)
                            {
                                const unsigned int priority = 0;
                                etn1.enqueue_command(ETN::PDUCommand{ETN::PDUCommandId::TURN_ON, sps_backup_heat_exchanger_1_power_channel, 0}, priority);
                                etn1.enqueue_command(ETN::PDUCommand{ETN::PDUCommandId::TURN_ON, sps_backup_heat_exchanger_2_power_channel, 0}, priority);
                                logger->warn("heat_exchanger_state: OFF --> ON");
                                heat_exchanger_state = heat_exchanger_state::ON;
                            }
                            else
                            {
                                logger->info("system_state: ENGAGED --> TERMINATED");
                                return 0;
                            }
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
