#include <exception>
#include <iostream>
#include <tuple>
#include <cstddef>
#include "boost/tokenizer.hpp"
#include "command_line.hh"
#include "etn_exception.hh"
#include "keys_exception.hh"
#include "aa_exception.hh"
#include "aa_actuated_valve_ipc_overlay.hh"

template<>
inline std::tuple<std::string, std::string>
CommandLine::get(const std::string& key, const std::tuple<std::string, std::string>& values) const
{
    boost::tokenizer<boost::escaped_list_separator<char> > tokenizer(get<std::string>(key, ""));
    std::vector<std::string> tokens;
    for (const auto& token: tokenizer)
        tokens.push_back(token);
    return tokens.size() == 2 ? std::make_tuple(tokens[0], tokens[1]) : values;
}

template<>
inline std::tuple<std::size_t, std::size_t>
CommandLine::get(const std::string& key, const std::tuple<std::size_t, std::size_t>& values) const
{
    try
    {
        const auto tokens = get(key, std::make_tuple(std::to_string(std::get<0>(values)), std::to_string(std::get<1>(values))));
        return std::make_tuple(std::stoull(std::get<0>(tokens)), std::stoull(std::get<1>(tokens)));
    }
    catch (const std::exception&)
    {
    }
    return values;
}

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        const auto devices = cl.get<std::tuple<std::string, std::string> >("--devices", {"etn1", "keys1"});
        const auto outlets = cl.get<std::tuple<std::size_t, std::size_t> >("--outlets", {1, 9});
        const auto channels = cl.get<std::tuple<std::size_t, std::size_t> >("--channels", {41, 42});
        AA::ActuatedValve av(
            { std::get<0>(devices), std::get<0>(outlets), std::get<1>(outlets) },
            { std::get<1>(devices), std::get<0>(channels), std::get<1>(channels) }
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
