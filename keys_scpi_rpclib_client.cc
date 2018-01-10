#include <exception>
#include <iostream>
#include <string>
#include <vector>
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
        const auto host = cl.get<std::string>("--host", "localhost");
        const auto port = cl.get<std::uint16_t>("--port", 55501);
        rpc::client rpc(host, port);
        if (cl.find("read") != -1)
        {
            const auto data = rpc.call("read?").as<std::vector<double> >();
            std::cerr << "data =";
            for (const auto& d: data)
                std::cerr << ' ' << d;
            std::cerr << std::endl;
        }
        if (cl.find("reset") != -1)
            rpc.call("reset");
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
