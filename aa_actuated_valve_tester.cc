#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <tuple>
#include <cstddef>
#include <cstdint>
#include "command_line.hh"
#include "ini_parser.hh"
#include "eaton_exception.hh"
#include "aa_actuated_valve.hh"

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
        AssuredAutomation::ActuatedValve<8> actuated_valve(address, port);
        if (cl.find("--get-valve-state") != -1)
        {
            const auto valve = cl.get<std::size_t>("--valve", 0);
            const auto state = actuated_valve.get_valve_state(valve);
            std::cerr << "valve = " << (state ? "no" : "nc") << std::endl;
        }
        if (cl.find("--get-power-state") != -1)
        {
            const auto valve = cl.get<std::size_t>("--valve", 0);
            const auto state = actuated_valve.get_power_state(valve);
            std::cerr << "power = " << (state ? "on" : "off") << std::endl;
        }
        if (cl.find("--get-state") != -1)
        {
            const auto valve = cl.get<std::size_t>("--valve", 0);
            const auto state = actuated_valve.get_state(valve);
            std::cerr << "valve = " << (std::get<0>(state) ? "no" : "nc") << ", power = " << (std::get<1>(state) ? "on" : "off") << std::endl;
        }
        if (cl.find("--set-valve-state") != -1)
        {
            const auto valve = cl.get<std::size_t>("--valve", 0);
            const auto state = cl.find("--no") != -1 && cl.find("--nc") == -1;
            actuated_valve.set_valve_state(valve, state);
        }
        if (cl.find("--set-power-state") != -1)
        {
            const auto valve = cl.get<std::size_t>("--valve", 0);
            const auto state = cl.find("--on") != -1 && cl.find("--off") == -1;
            actuated_valve.set_power_state(valve, state);
        }
        if (cl.find("--set-state") != -1)
        {
            const auto valve = cl.get<std::size_t>("--valve", 0);
            const auto valve_state = cl.find("--no") != -1 && cl.find("--nc") == -1;
            const auto power_state = cl.find("--on") != -1 && cl.find("--off") == -1;
            actuated_valve.set_state(valve, std::make_tuple(valve_state, power_state));
        }
    }
    catch (const Eaton::Exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
