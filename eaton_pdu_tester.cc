#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <cstddef>
#include <cstdint>
#include "command_line.hh"
#include "ini_parser.hh"
#include "eaton_exception.hh"
#include "eaton_pdu.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        // System configuration
        std::unique_ptr<IniParser> system_ini(
            new IniParser(cl.get("--configuration", "system.ini").c_str()));
        const auto device = cl.get("--device", "eaton1");
        const auto address = cl.get("--address", system_ini->get<std::string>(device, "address"));
        const auto port = cl.get("--port", system_ini->get<std::string>(device, "port"));
        // System configuration file is no longer needed
        system_ini.reset();
        ETN::PDU<16> pdu(address, port);
        if (cl.find("--get-startup-state") != -1)
        {
            auto outlet = cl.get<std::size_t>("--outlet", 0);
            if (outlet == 0)
            {
                const auto state = pdu.get_startup_state();
                for (outlet = 16; 0 < outlet; --outlet)
                    std::cerr << state[outlet - 1];
                std::cerr << std::endl;
            }
            else
            {
                const auto state = pdu.get_startup_state(outlet);
                std::cerr << state << std::endl;
            }
        }
        if (cl.find("--set-startup-state") != -1)
        {
            const auto outlet = cl.get<std::size_t>("--outlet", 0);
            const auto state = cl.find("--off") != -1 ? 0 : cl.find("--on") != -1 ? 1 : cl.find("--last") != -1 ? 2 : cl.get<int>("--state", 0);
            pdu.set_startup_state(outlet, state);
        }
        if (cl.find("--get-state") != -1)
        {
            auto outlet = cl.get<std::size_t>("--outlet", 0);
            if (outlet == 0)
            {
                const auto state = pdu.get_state();
                for (outlet = 16; 0 < outlet; --outlet)
                    std::cerr << (state & (1 << (outlet - 1)) ? '1' : '0');
                std::cerr << std::endl;
            }
            else
            {
                const auto state = pdu.get_state(outlet);
                std::cerr << (state ? '1' : '0') << std::endl;
            }
        }
        if (cl.find("--turn-on") != -1)
        {
            const auto outlet = cl.get<std::size_t>("--outlet", 0);
            const auto delay = cl.get<std::int32_t>("--delay", 0);
            pdu.turn_on(outlet, delay);
        }
        if (cl.find("--turn-off") != -1)
        {
            const auto outlet = cl.get<std::size_t>("--outlet", 0);
            const auto delay = cl.get<std::int16_t>("--delay", 0);
            pdu.turn_off(outlet, delay);
        }
        if (cl.find("--set-state") != -1)
        {
            const auto outlet = cl.get<std::size_t>("--outlet", 0);
            const auto state = cl.find("--off") != -1 ? 0 : cl.find("--on") != -1 ? 1 : cl.get<int>("--state", 0);
            pdu.set_state(outlet, !!state);
        }
    }
    catch (const ETN::Exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
