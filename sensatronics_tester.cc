#include <exception>
#include <iostream>
#include "command_line.hh"
#include "sensatronics.hh"

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        const auto address = cl.get("--address", "127.0.0.1");
        Sensatronics::U16 u16(address);
        if (cl.find("--get-data") != -1)
        {
            for (const auto& data: u16.get_data())
                std::cerr << data << std::endl;
        }
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
