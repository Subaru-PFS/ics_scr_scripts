#include <exception>
#include <iostream>
#include <cstddef>
#include <cstdint>

#include "Ice/Ice.h"
#include "eaton_epdu_ice.hh"

#include "command_line.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        const auto host = cl.get("--host", "localhost");
        const auto port = cl.get("--port", "55515");
        Ice::CommunicatorHolder communicator(argc, argv);
        auto base = communicator->stringToProxy(("EPDU16:default -h " + host + " -p " + port).c_str());
        auto proxy = Ice::uncheckedCast<Eaton::EPDU16IcePrx>(base);
        if (cl.find("--get-state") != -1)
        {
            auto outlet = cl.get<std::size_t>("--outlet", 0);
            if (outlet == 0)
            {
                const auto state = static_cast<std::uint32_t>(proxy->get_states());
                for (outlet = 16; 0 < outlet; --outlet)
                    std::cerr << (state & (1 << (outlet - 1)) ? '1' : '0');
                std::cerr << std::endl;
            }
            else
            {
                const auto state = proxy->get_state(static_cast<int>(outlet));
                std::cerr << (state ? '1' : '0') << std::endl;
            }
        }
        if (cl.find("--turn-on") != -1)
        {
            const auto outlet = cl.get<std::size_t>("--outlet", 0);
            proxy->turn_on(static_cast<int>(outlet));
        }
        if (cl.find("--turn-off") != -1)
        {
            const auto outlet = cl.get<std::size_t>("--outlet", 0);
            proxy->turn_off(static_cast<int>(outlet));
        }
        if (cl.find("--set-state") != -1)
        {
            const auto outlet = cl.get<std::size_t>("--outlet", 0);
            if (outlet == 0)
            {
                const auto state = cl.get<std::uint32_t>("--state", 0);
                proxy->set_states(static_cast<int>(state));
            }
            else
            {
                const auto state = cl.find("--on") != -1 && cl.find("--off") == -1;
                proxy->set_state(static_cast<int>(outlet), state);
            }
        }
    }
    catch (const Ice::Exception& e)
    {
        std::cerr << e << std::endl;
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
