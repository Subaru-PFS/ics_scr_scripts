#include <exception>
#include <iostream>
#include <cstddef>
#include <cstdint>

#include "rpc/client.h"
#include "rpc/rpc_error.h"

#include "command_line.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        const auto host = cl.get("--host", "localhost");
        const auto port = cl.get<std::uint16_t>("--port", 55506);
        rpc::client rpc(host, port);
        if (cl.find("--get-state") != -1)
        {
            auto outlet = cl.get<std::size_t>("--outlet", 0);
            if (outlet == 0)
            {
                const auto state = rpc.call("all_state?").as<std::uint32_t>();
                for (outlet = 16; 0 < outlet; --outlet)
                    std::cerr << (state & (1 << (outlet - 1)) ? '1' : '0');
                std::cerr << std::endl;
            }
            else
            {
                const auto state = rpc.call("state?", outlet).as<bool>();
                std::cerr << (state ? '1' : '0') << std::endl;
            }
        }
        if (cl.find("--turn-on") != -1)
        {
            const auto outlet = cl.get<std::size_t>("--outlet", 0);
            rpc.call("turn_on", outlet);
        }
        if (cl.find("--turn-off") != -1)
        {
            const auto outlet = cl.get<std::size_t>("--outlet", 0);
            rpc.call("turn_off", outlet);
        }
        if (cl.find("--set-state") != -1)
        {
            const auto outlet = cl.get<std::size_t>("--outlet", 0);
            if (outlet == 0)
            {
                const auto state = cl.get<std::uint32_t>("--state", 0);
                rpc.call("all_state", state);
            }
            else
            {
                const auto state = cl.find("--on") != -1 && cl.find("--off") == -1;
                rpc.call("state", outlet, state);
            }
        }
    }
    catch (rpc::rpc_error& e)
    {
        std::cerr << e.what() << std::endl;
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
