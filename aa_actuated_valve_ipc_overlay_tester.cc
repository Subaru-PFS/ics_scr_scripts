#include <exception>
#include <iostream>
#include <tuple>
#include <cstddef>
#include "command_line.hh"
#include "eaton_exception.hh"
#include "keysight_exception.hh"
#include "aa_exception.hh"
#include "aa_actuated_valve_ipc_overlay.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        const auto etn_device = cl.get("--eaton-device", "eaton1");
        const auto keys_device = cl.get("--keysight-device", "keysight1");
        const auto valve_outlet = cl.get<std::size_t>("--valve-outlet", 1);
        const auto power_outlet = cl.get<std::size_t>("--power-outlet", 2);
        const auto cw_channel = cl.get<std::size_t>("--cw-channel", 1);
        const auto ccw_channel = cl.get<std::size_t>("--ccw-channel", 2);
        AA::ActuatedValve av(
            { etn_device, valve_outlet, power_outlet },
            { keys_device, cw_channel, ccw_channel }
            );
        if (cl.find("--get-valve-state") != -1)
        {
            const auto state = av.get_valve_state();
            std::cerr << "valve = " << (state ? "open" : "closed") << std::endl;
        }
        if (cl.find("--get-power-state") != -1)
        {
            const auto state = av.get_power_state();
            std::cerr << "power = " << (state ? "on" : "off") << std::endl;
        }
        if (cl.find("--get-limit-state") != -1)
        {
            const auto state = av.get_limit_state();
            std::cerr << "limit = " << (state ? "ccw" : !state ? "cw" : "indeterminate") << std::endl;
        }
        if (cl.find("--get-state") != -1)
        {
            const auto state = av.get_state();
            std::cerr << "valve = " << (std::get<0>(state) ? "open" : "closed")
                      << ", power = " << (std::get<1>(state) ? "on" : "off")
                      << ", limit = " << (std::get<2>(state) ? "ccw" : !std::get<2>(state) ? "cw" : "indeterminate")
                      << std::endl;
        }
        if (cl.find("--set-valve-state") != -1)
        {
            const auto state = cl.find("--open") != -1 && cl.find("--close") == -1;
            av.set_valve_state(state);
        }
        if (cl.find("--set-power-state") != -1)
        {
            const auto state = cl.find("--on") != -1 && cl.find("--off") == -1;
            av.set_power_state(state);
        }
        if (cl.find("--set-state") != -1)
        {
            const auto valve_state = cl.find("--open") != -1 && cl.find("--close") == -1;
            const auto power_state = cl.find("--on") != -1 && cl.find("--off") == -1;
            av.set_state(valve_state, power_state);
        }
        if (cl.find("--close-valve") != -1)
        {
            auto f = av.close();
            std::cerr << f.get() << std::endl;
        }
        if (cl.find("--open-valve") != -1)
        {
            auto f = av.open();
            std::cerr << f.get() << std::endl;
        }
    }
    catch (const AA::Exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    catch (const ETN::Exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    catch (const KEYS::Exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
