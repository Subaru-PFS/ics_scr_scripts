#include <exception>
#include <iostream>
#include <cstddef>
#include <ctime>
#include "command_line.hh"
#include "signal_exception.hh"
#include "logger.hh"

#include "etn_pdu_ipc.hh"
#include "edgetech_htpb_ipc.hh"
#include "scr_rhc_ipc.hh"

int
main(int argc, char** argv)
{
    const CommandLine cl(argc, argv);
    try
    {
        const auto etn_device = cl.get("--etn-device", "etn3");
        const auto htpb_device = cl.get("--htpb-device", "htpb1");
        const auto rhc_device = cl.get("--rhc-device", "rhc");
        const auto period = cl.get<std::time_t>("--period", 5);
        auto upper_threshold = cl.get("--upper-threshold", 40.0);
        auto lower_threshold = cl.get("--lower-threshold", 20.0);
        auto system_state = SCR::RHCStateId::OPEN_LOOP;
        auto logger = Logger::get_logger(rhc_device, cl.get("--log-file", rhc_device + ".log"));
        ETN::PDUIPC etn(etn_device);
        Edgetech::HTPBIPC htpb(htpb_device);
        SCR::RHCIPC rhc(rhc_device);
        rhc.ref_data().upper_threshold = upper_threshold;
        rhc.ref_data().lower_threshold = lower_threshold;
        rhc.ref_data().system_state = system_state;
        for (;;)
        {
            try
            {
                __BeginSignalExceptionTryContext1(SIGINT)
                std::size_t quantum = 0;
                for (;;)
                {
                    struct ::timespec delay = {0, period > 0 ? 100000000 : 0};
                    std::size_t nquanta = period > 0 ? 10 * period : 1;
                    if (quantum % 50 == 0) // at least every 5000 ms
                    {
                        struct ::timespec timestamp;
                        ::clock_gettime(CLOCK_REALTIME, &timestamp);
                        const auto process_variable = htpb.ref_data().readings[2]; // relative humidity (%)
                        const auto valve_state = etn.ref_data().states[15] ? SCR::RHCValveStateId::VALVE_OPEN : SCR::RHCValveStateId::VALVE_CLOSED;
                        if (quantum == 0)
                        {
                            if (system_state == SCR::RHCStateId::CLOSED_LOOP)
                            {
                                if (process_variable >= upper_threshold && valve_state == SCR::RHCValveStateId::VALVE_CLOSED)
                                {
                                    const ETN::PDUCommand command = {ETN::PDUCommandId::SET_STATE, 16, 1};
                                    etn.enqueue_command(command);
                                    logger->info("valve_state = closed -> open");
                                }
                                else if (process_variable <= lower_threshold && valve_state == SCR::RHCValveStateId::VALVE_OPEN)
                                {
                                    const ETN::PDUCommand command = {ETN::PDUCommandId::SET_STATE, 16, 0};
                                    etn.enqueue_command(command);
                                    logger->info("valve_state = open -> closed");
                                }
                            }
                        }
                        rhc.ref_data().process_variable = process_variable;
                        rhc.ref_data().valve_state = valve_state;
                        rhc.ref_data().timestamp = timestamp;
                        logger->info("data = {}", rhc.ref_data());
                    }
                    ++quantum;
                    if (quantum >= nquanta)
                        quantum = 0;
                    SCR::RHCCommand command;
                    unsigned int priority;
                    while (rhc.dequeue_command(command, priority))
                    {
                        logger->info("command = {}", command);
                        if (command.id == SCR::RHCCommandId::RUN_START)
                            rhc.ref_data().system_state = system_state = SCR::RHCStateId::CLOSED_LOOP;
                        else if (command.id == SCR::RHCCommandId::RUN_STOP)
                            rhc.ref_data().system_state = system_state = SCR::RHCStateId::OPEN_LOOP;
                        else if (command.id == SCR::RHCCommandId::UPPER_THRESHOLD)
                            rhc.ref_data().upper_threshold = upper_threshold = command.data;
                        else if (command.id == SCR::RHCCommandId::LOWER_THRESHOLD)
                            rhc.ref_data().lower_threshold = lower_threshold = command.data;
                        else if (command.id == SCR::RHCCommandId::DRY_AIR_ON)
                        {
                            rhc.ref_data().system_state = system_state = SCR::RHCStateId::OPEN_LOOP;
                            const ETN::PDUCommand command = {ETN::PDUCommandId::SET_STATE, 16, 1};
                            etn.enqueue_command(command);
                            logger->info("valve_state = open");
                        }
                        else if (command.id == SCR::RHCCommandId::DRY_AIR_OFF)
                        {
                            rhc.ref_data().system_state = system_state = SCR::RHCStateId::OPEN_LOOP;
                            const ETN::PDUCommand command = {ETN::PDUCommandId::SET_STATE, 16, 0};
                            etn.enqueue_command(command);
                            logger->info("valve_state = closed");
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
