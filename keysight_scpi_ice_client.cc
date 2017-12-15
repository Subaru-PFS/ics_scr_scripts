#include <exception>
#include <iostream>

#include "Ice/Ice.h"
#include "keysight_scpi_ice.hh"

#include "command_line.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        const auto host = cl.get("--host", "localhost");
        const auto port = cl.get("--port", "55513");
        Ice::CommunicatorHolder communicator(argc, argv);
        auto base = communicator->stringToProxy(("SCPI:default -h " + host + " -p " + port).c_str());
        auto proxy = Ice::uncheckedCast<Keysight::SCPIIcePrx>(base);
        if (cl.find("read") != -1)
        {
            const auto data = proxy->read();
            std::cerr << "data =";
            for (const auto& d: data)
                std::cerr << ' ' << d;
            std::cerr << std::endl;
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
