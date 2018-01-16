#include <algorithm>
#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <cstddef>
#include <cstdint>
#include <ctime>

#include "smc_hrz_ipc.hh"

#include "signal_exception.hh"
#include "socket_exception.hh"
#include "command_line.hh"
#include "ini_parser.hh"
#include "logger.hh"
#include "smc_exception.hh"
#include "smc_hrz.hh"

inline std::ostream&
operator<<(std::ostream& os, const SMC::HRZData& data)
{
    os << data.registers[0x0000] << ' ' << data.registers[0x0001]
       << ' ' << data.registers[0x0002] << ' ' << data.registers[0x0003]
       << ' ' << data.registers[0x0004] << ' ' << data.registers[0x0005]
       << ' ' << data.registers[0x0006] << ' ' << data.registers[0x000b]
       << ' ' << data.registers[0x000c] << ' ' << data.registers[0x000d];
    return os;
}

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        // System configuration
        std::unique_ptr<IniParser> ini(
            new IniParser(cl.get("--configuration", "system.ini")));
        const auto period = cl.get<std::time_t>("--period", 5);
        const auto device = cl.get("--device", "smc1");
        const auto address = cl.get("--address", ini->get<std::string>(device, "address"));
        const auto port = cl.get("--port", ini->get<std::string>(device, "port"));
        const auto slave = cl.get("--slave", ini->get<std::uint8_t>(device, "slave"));
        auto logger = Logger::get_logger(device, cl.get("--log-file", device + ".log"));
        // System configuration file is no longer needed
        ini.reset();
        SMC::HRZIPC ipc(device);
        for (;;)
        {
            try
            {
                SMC::HRZThermoChiller smc(address, port, slave);
                __BeginSignalExceptionTryContext1(SIGINT)
                const struct ::timespec delay = { 0, period > 0 ? 100000000 : 0 };
                const std::size_t nquanta = period > 0 ? 10 * period : 1;
                std::size_t quantum = 0;
                for (;;)
                {
                    if (quantum == 0)
                    {
                        struct ::timespec sample_time;
                        ::clock_gettime(CLOCK_REALTIME, &sample_time);
                        const auto registers = smc.read_registers(0x0000, 16);
                        std::copy(registers.cbegin(), registers.cend(), ipc.ref_data().registers);
                        ipc.ref_data().timestamp = sample_time.tv_sec;
                        logger->info("data = {} {} {}", sample_time.tv_sec, sample_time.tv_nsec, ipc.ref_data());
                    }
                    ++quantum;
                    if (quantum == nquanta)
                        quantum = 0;
                    SMC::HRZCommand command;
                    unsigned int priority;
                    while (ipc.dequeue_command(command, priority))
                    {
                        logger->info("command = ({}, {})", command.id, command.data);
                        if (command.id == SMC::HRZCommandId::SET_TEMPERATURE)
                            smc.set_temperature(static_cast<std::int16_t>(command.data));
                        else if (command.id == SMC::HRZCommandId::SET_FLOW_RATE)
                            smc.set_flow_rate(static_cast<std::int16_t>(command.data));
                        else if (command.id == SMC::HRZCommandId::RUN_START)
                            smc.run_start();
                        else if (command.id == SMC::HRZCommandId::RUN_STOP)
                            smc.run_stop();
                    }
                    ::nanosleep(&delay, 0);
                }
            }
            catch (const SMC::Exception& e)
            {
                std::cerr << e.what() << std::endl;
            }
            catch (const net::exception& e)
            {
                std::cerr << e.what() << std::endl;
            }
            catch (const Signal::Interrupt& e)
            {
                std::cerr << e.what() << std::endl;
                break;
            }
            const struct ::timespec restart_delay = { period, 0 };
            ::nanosleep(&restart_delay, 0);
        }
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
