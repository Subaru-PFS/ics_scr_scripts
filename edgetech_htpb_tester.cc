#include <exception>
#include <iostream>
#include "command_line.hh"
#include "edgetech_htpb.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        const auto address = cl.get("--address", "133.40.165.151");
        const auto port = cl.get("--port", "2101");
        const auto timeout = cl.get<long>("--timeout", 500);
        Edgetech::HTPB htpb(address, port, timeout);
        if (cl.find("--get-data") != -1)
        {
            for (const auto& data: htpb.get_data())
                std::cerr << data << std::endl;
        }
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
