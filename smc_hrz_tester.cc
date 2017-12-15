#include <algorithm>
#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <cmath>
#include <cstdint>
#include <ctime>
#include "signal_exception.hh"
#include "command_line.hh"
#include "ini_parser.hh"
#include "smc_hrz.hh"
#include "smc_exception.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        // System configuration
        std::unique_ptr<IniParser> system_ini(
            new IniParser(cl.get("--configuration", "system.ini").c_str()));
        const auto device = cl.get("--device", "smc1");
        const auto address = cl.get("--address", system_ini->get<std::string>(device, "address"));
        const auto port = cl.get("--port", system_ini->get<std::string>(device, "port"));
        const auto slave = cl.get("--slave", system_ini->get<std::uint8_t>(device, "slave"));
        // System configuration file is no longer needed
        system_ini.reset();
        SMC::HRZThermoChiller smc(address, port, slave);
        if (cl.find("--run-start") != -1)
            smc.run_start();
        if (cl.find("--run-stop") != -1)
            smc.run_stop();
        if (cl.find("--run-state") != -1)
            std::cerr << "chiller " << (smc.run_state() ? "" : "not ") << "running" << std::endl;
        if (cl.find("--discharging-temperature") != -1)
        {
            const auto period = std::max(static_cast<std::time_t>(0), cl.get<std::time_t>("--period", 0));
            if (period > 0)
                try
                {
                    __BeginSignalExceptionTryContext1(SIGINT)
                    for (;;)
                    {
                        std::cerr << "discharging_temperature = " << (smc.discharge_temperature() / 10.0) << " C" << std::endl;
                        const struct ::timespec delay = { period - 1, 900000000 };
                        ::nanosleep(&delay, 0);
                    }
                }
                catch (const Signal::Interrupt&)
                {
                }
            else
                std::cerr << "discharging_temperature = " << (smc.discharge_temperature() / 10.0) << " C" << std::endl;
        }
        if (cl.find("--discharging-flow-rate") != -1)
        {
            const auto period = std::max(static_cast<std::time_t>(0), cl.get<std::time_t>("--period", 0));
            if (period > 0)
                try
                {
                    __BeginSignalExceptionTryContext1(SIGINT)
                    for (;;)
                    {
                        std::cerr << "discharging_flow_rate = " << (smc.discharge_flow_rate() / 10.0) << (smc.status_flag() & 0x8 ? " GPM" : " LPM") << std::endl;
                        const struct ::timespec delay = { period - 1, 900000000 };
                        ::nanosleep(&delay, 0);
                    }
                }
                catch (const Signal::Interrupt&)
                {
                }
            else
                std::cerr << "discharging_flow_rate = " << (smc.discharge_flow_rate() / 10.0) << (smc.status_flag() & 0x8 ? " GPM" : " LPM") << std::endl;
        }
        if (cl.find("--discharging-pressure") != -1)
            if (smc.status_flag() & 0x10)
                std::cerr << "discharging_pressure = " << smc.discharge_pressure() << " PSI" << std::endl;
            else
                std::cerr << "discharging_pressure = " << (smc.discharge_pressure() / 100.0) << " MPa" << std::endl;
        if (cl.find("--set-temperature") != -1)
        {
            const auto set_temperature = cl.get("--set-temperature", 0.0);
            if (5.0 <= set_temperature && set_temperature <= 35.0)
                smc.set_temperature(std::round(10.0 * set_temperature));
            else
                std::cerr << "set_temperature = " << (smc.set_temperature() / 10.0) << " C" << std::endl;
        }
        if (cl.find("--status-flag") != -1)
            std::cerr << "status_flag = " << smc.status_flag() << std::endl;
        if (cl.find("--alarm-flag-1") != -1)
            std::cerr << "alarm_flag_1 = " << smc.alarm_flag_1() << std::endl;
        if (cl.find("--alarm-flag-2") != -1)
            std::cerr << "alarm_flag_2 = " << smc.alarm_flag_2() << std::endl;
        if (cl.find("--read-registers") != -1)
        {
            const auto smc_registers = smc.read_registers(0x0000, 16);
            std::cerr << "smc_registers[ 0] = " << smc_registers[0x0000] << "\t# Circulating Fluid Discharging Temperature" << std::endl;
            std::cerr << "smc_registers[ 1] = " << smc_registers[0x0001] << "\t# Circulating Fluid Discharging Flow Rate" << std::endl;
            std::cerr << "smc_registers[ 2] = " << smc_registers[0x0002] << "\t# Circulating Fluid Discharging Pressure" << std::endl;
            std::cerr << "smc_registers[ 3] = " << smc_registers[0x0003] << "\t# Circulating Fluid Electrical Resistance" << std::endl;
            std::cerr << "smc_registers[ 4] = " << smc_registers[0x0004] << "\t# Status Flag" << std::endl;
            std::cerr << "smc_registers[ 5] = " << smc_registers[0x0005] << "\t# Alarm Flag 1" << std::endl;
            std::cerr << "smc_registers[ 6] = " << smc_registers[0x0006] << "\t# Alarm Flag 2" << std::endl;
            std::cerr << "smc_registers[11] = " << smc_registers[0x000b] << "\t# Circulating Fluid Set Temperature" << std::endl;
            std::cerr << "smc_registers[12] = " << smc_registers[0x000c] << std::endl;
            std::cerr << "smc_registers[13] = " << smc_registers[0x000d] << "\t# Circulating Fluid Set Flow Rate" << std::endl;
        }
    }
    catch (const SMC::Exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
