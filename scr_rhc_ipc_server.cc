#include <exception>
#include <iostream>
#include <variant>
#include <cstddef>
#include <ctime>
#include "signal_exception.hh"
#include "command_line.hh"
#include "logger.hh"
#include "overload.hh"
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
        auto system_state = SCR::IPC::RHC::SystemState::OPEN_LOOP;
        auto logger = Logger::get_logger(rhc_device, cl.get("--log-file", rhc_device + ".log"));
        ETN::IPC::PDU etn(etn_device);
        Edgetech::IPC::HTPB htpb(htpb_device);
        SCR::IPC::RHC rhc(rhc_device);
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
                        const auto valve_state = etn.ref_data().states[15] ? SCR::IPC::RHC::ValveState::VALVE_OPEN : SCR::IPC::RHC::ValveState::VALVE_CLOSED;
                        if (quantum == 0)
                        {
                            if (system_state == SCR::IPC::RHC::SystemState::CLOSED_LOOP)
                            {
                                if (process_variable >= upper_threshold && valve_state == SCR::IPC::RHC::ValveState::VALVE_CLOSED)
                                {
                                    etn.enqueue_command(ETN::IPC::PDU::SetState(16, true));
                                    logger->info("valve_state = closed -> open");
                                }
                                else if (process_variable <= lower_threshold && valve_state == SCR::IPC::RHC::ValveState::VALVE_OPEN)
                                {
                                    etn.enqueue_command(ETN::IPC::PDU::SetState(16, false));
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
                    SCR::IPC::RHC::Command command;
                    unsigned int priority;
                    while (rhc.dequeue_command(command, priority))
                    {
                        logger->info("command = {}", command);
                        std::visit(
                            ext::overload
                            {
                                [](const SCR::IPC::RHC::NoOperation&)
                                {
                                    // no-op
                                },
                                [&](const SCR::IPC::RHC::RunStart&)
                                {
                                    rhc.ref_data().system_state = system_state = SCR::IPC::RHC::SystemState::CLOSED_LOOP;
                                },
                                [&](const SCR::IPC::RHC::RunStop&)
                                {
                                    rhc.ref_data().system_state = system_state = SCR::IPC::RHC::SystemState::OPEN_LOOP;
                                },
                                [&](const SCR::IPC::RHC::UpperThreshold& command)
                                {
                                    rhc.ref_data().upper_threshold = upper_threshold = command.threshold;
                                },
                                [&](const SCR::IPC::RHC::LowerThreshold& command)
                                {
                                    rhc.ref_data().lower_threshold = lower_threshold = command.threshold;
                                },
                                [&](const SCR::IPC::RHC::DryAirOn&)
                                {
                                    rhc.ref_data().system_state = system_state = SCR::IPC::RHC::SystemState::OPEN_LOOP;
                                    etn.enqueue_command(ETN::IPC::PDU::TurnOn(16));
                                    logger->info("valve_state = open");
                                },
                                [&](const SCR::IPC::RHC::DryAirOff&)
                                {
                                    rhc.ref_data().system_state = system_state = SCR::IPC::RHC::SystemState::OPEN_LOOP;
                                    etn.enqueue_command(ETN::IPC::PDU::TurnOff(16));
                                    logger->info("valve_state = closed");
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
