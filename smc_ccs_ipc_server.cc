#include <exception>
#include <iostream>
#include <string>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <cstdlib>
#include <ctime>
#include "boost/circular_buffer.hpp"
#include "command_line.hh"
#include "signal_exception.hh"

#include "keysight_34972a_34901a_ipc.hh"
#include "smc_hrz_ipc.hh"
#include "smc_ccs_ipc.hh"

#include "pid_controller.hh"

int
main(int argc, char** argv)
{
    const CommandLine cl(argc, argv);
    try
    {
        const auto keysight_device = cl.get("--keysight-device", "keysight1");
        const auto smc_device = cl.get("--smc-device", "smc1");
        Keysight::DAQIPC keysight(keysight_device);
        SMC::HRZIPC smc(smc_device);
        SMC::CCSIPC ccs("ccs");
        PIDController pidc;
        pidc.setpoint_value(cl.get("--target-temperature", 5.0));
        pidc.offset_value(cl.get("--offset-temperature", 0.0));
        pidc.proportional_gain(cl.get("--proportional-gain", 1.0));
        pidc.integral_gain(cl.get("--integral-gain", 0.005));
        pidc.derivative_gain(cl.get("--derivative-gain", 0.005));
        pidc.integral_limit(cl.get("--integral-limit", 1.0));
        pidc.back_calculation_gain(cl.get("--back-calculation-gain", 1.0));
        pidc.control_limit(cl.get("--control-limit", 1.0));
        auto control_hysteresis = cl.get("--control-hysteresis", 0.0);
        auto sampling_interval = cl.get<std::time_t>("--period", 5);
        auto system_state = SMC::CCSStateId::OPEN_LOOP;
        const auto ipc_timeout = cl.get("--ipc-timeout", 2 * sampling_interval);
        boost::circular_buffer<std::int16_t> control_ivalue(2);
        ccs.ref_data().setpoint_value = pidc.setpoint_value();
        ccs.ref_data().offset_value = pidc.offset_value();
        ccs.ref_data().proportional_gain = pidc.proportional_gain();
        ccs.ref_data().integral_gain = pidc.integral_gain();
        ccs.ref_data().derivative_gain = pidc.derivative_gain();
        ccs.ref_data().integral_limit = pidc.integral_limit();
        ccs.ref_data().back_calculation_gain = pidc.back_calculation_gain();
        ccs.ref_data().control_limit = pidc.control_limit();
        ccs.ref_data().control_hysteresis = control_hysteresis;
        ccs.ref_data().sampling_interval = sampling_interval;
        ccs.ref_data().system_state = system_state;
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
                        struct ::timespec sample_time;
                        ::clock_gettime(CLOCK_REALTIME, &sample_time);
                        const bool keysight_ipc_timeout = keysight.ref_data().timestamp + ipc_timeout < sample_time.tv_sec;
                        const bool smc_ipc_timeout = smc.ref_data().timestamp + ipc_timeout < sample_time.tv_sec;
                        if (keysight_ipc_timeout)
                            std::cerr << "*** keysight data is stale ***" << std::endl;
                        if (smc_ipc_timeout)
                            std::cerr << "*** smc data is stale ***" << std::endl;
                        if (!keysight_ipc_timeout && !smc_ipc_timeout)
                        {
                            const auto process_temperature = keysight.ref_data().readings[0];
                            std::uint16_t smc1_registers[16];
                            for (std::size_t i = 0; i != 16; ++i)
                                smc1_registers[i] = smc.ref_data().registers[i];
                            pidc.process_value(process_temperature, sample_time);
                            ccs.ref_data().process_value = process_temperature;
                            ccs.ref_data().control_value = pidc.control_value();
                            ccs.ref_data().timestamp = sample_time.tv_sec;
                            std::cout << sample_time.tv_sec << ' ' << sample_time.tv_nsec
                                      << ' ' << smc1_registers[0x0000] << ' ' << smc1_registers[0x0002]
                                      << ' ' << smc1_registers[0x0003] << ' ' << smc1_registers[0x0004]
                                      << ' ' << smc1_registers[0x0005] << ' ' << smc1_registers[0x0006]
                                      << ' ' << smc1_registers[0x0007] << ' ' << smc1_registers[0x0009]
                                      << ' ' << smc1_registers[0x000b]
                                      << ' ' << process_temperature << ' ' << pidc.control_value() << std::endl;
                            if (system_state == SMC::CCSStateId::CLOSED_LOOP)
                            {
                                control_ivalue.push_front(static_cast<std::int16_t>(std::round(1e1 * pidc.control_value())));
                                if (control_ivalue.size() > 1 && std::abs(control_ivalue[0] - control_ivalue[1]) == 1)
                                    control_ivalue[0] = static_cast<std::int16_t>(
                                        std::round(1e1 * (pidc.control_value() - (control_ivalue[0] - control_ivalue[1]) * control_hysteresis)));
                                if (control_ivalue.size() < 2 || control_ivalue[0] != control_ivalue[1])
                                {
                                    const SMC::HRZCommand command = { SMC::HRZCommandId::SET_TEMPERATURE, control_ivalue[0] };
                                    const unsigned int priority = 0;
                                    smc.enqueue_command(command, priority);
                                    std::cerr << "*** setpoint_value = ";
                                    if (control_ivalue.size() == 2)
                                        std::cerr << control_ivalue[1] << " -> ";
                                    std::cerr << control_ivalue[0] << " ***" << std::endl;
                                }
                            }
                            else if (system_state == SMC::CCSStateId::OPEN_LOOP)
                                control_ivalue.clear();
                        }
                    }
                    ++quantum;
                    if (quantum >= nquanta)
                        quantum = 0;
                    SMC::CCSCommand command;
                    unsigned int priority;
                    while (ccs.dequeue_command(command, priority))
                    {
                        std::cerr << "command = (" << command.id << ", " << command.idata << ", " << command.data << ")" << std::endl;
                        if (command.id == SMC::CCSCommandId::SETPOINT_VALUE)
                        {
                            ccs.ref_data().setpoint_value = command.data;
                            pidc.setpoint_value(command.data);
                        }
                        else if (command.id == SMC::CCSCommandId::OFFSET_VALUE)
                        {
                            ccs.ref_data().offset_value = command.data;
                            pidc.offset_value(command.data);
                        }
                        else if (command.id == SMC::CCSCommandId::PROPORTIONAL_GAIN)
                        {
                            ccs.ref_data().proportional_gain = command.data;
                            pidc.proportional_gain(command.data);
                        }
                        else if (command.id == SMC::CCSCommandId::INTEGRAL_GAIN)
                        {
                            ccs.ref_data().integral_gain = command.data;
                            pidc.integral_gain(command.data);
                        }
                        else if (command.id == SMC::CCSCommandId::DERIVATIVE_GAIN)
                        {
                            ccs.ref_data().derivative_gain = command.data;
                            pidc.derivative_gain(command.data);
                        }
                        else if (command.id == SMC::CCSCommandId::INTEGRAL_LIMIT)
                        {
                            ccs.ref_data().integral_limit = command.data;
                            pidc.integral_limit(command.data);
                        }
                        else if (command.id == SMC::CCSCommandId::BACK_CALCULATION_GAIN)
                        {
                            ccs.ref_data().back_calculation_gain = command.data;
                            pidc.back_calculation_gain(command.data);
                        }
                        else if (command.id == SMC::CCSCommandId::CONTROL_LIMIT)
                        {
                            ccs.ref_data().control_limit = command.data;
                            pidc.control_limit(command.data);
                        }
                        else if (command.id == SMC::CCSCommandId::CONTROL_HYSTERESIS)
                        {
                            ccs.ref_data().control_hysteresis = command.data;
                            control_hysteresis = command.data;
                        }
                        else if (command.id == SMC::CCSCommandId::SAMPLING_INTERVAL)
                        {
                            ccs.ref_data().sampling_interval = command.idata;
                            sampling_interval = command.idata;
                        }
                        else if (command.id == SMC::CCSCommandId::RUN_START)
                        {
                            ccs.ref_data().system_state = system_state = SMC::CCSStateId::CLOSED_LOOP;
#if 0
                            const SMC::HRZCommand command = { SMC::HRZCommandId::RUN_START, 0 };
                            const unsigned int priority = 0;
                            smc.enqueue_command(command, priority);
#endif
                        }
                        else if (command.id == SMC::CCSCommandId::RUN_STOP)
                        {
                            ccs.ref_data().system_state = system_state = SMC::CCSStateId::OPEN_LOOP;
#if 0
                            const SMC::HRZCommand command = { SMC::HRZCommandId::RUN_STOP, 0 };
                            const unsigned int priority = 0;
                            smc.enqueue_command(command, priority);
#endif
                        }
                    }
                    ::nanosleep(&delay, 0);
                }
            }
            catch (const Signal::Interrupt& e)
            {
                std::cerr << e.what() << std::endl;
                break;
            }
            const struct ::timespec restart_delay = { sampling_interval, 0 };
            ::nanosleep(&restart_delay, 0);
        }
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
