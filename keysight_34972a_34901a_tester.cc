#include <exception>
#include <iostream>
#include <memory>
#include <ctime>
#include "command_line.hh"
#include "ini_parser.hh"
#include "signal_exception.hh"
#include "keysight_exception.hh"
#include "keysight_34972a_34901a.hh"

int
main(int argc, char** argv)
{
    const CommandLine cl(argc, argv);
    try
    {
        // System configuration
        std::unique_ptr<IniParser> system_ini(
            new IniParser(cl.get("--configuration", "system.ini").c_str()));
        const auto device = cl.get("--device", "keysight1");
        const auto address = system_ini->get<std::string>(device, "address");
        const auto port = system_ini->get<std::string>(device, "port");
        // System configuration file is no longer needed
        system_ini.reset();
        Keysight::DAQ daq(address, port);
        daq.execute("CONFIGURE:TEMPERATURE TCOUPLE,J,(@101:120)");
        daq.execute("ROUTE:SCAN (@101:120)");
        __BeginSignalExceptionTryContext1(SIGINT)
        for (;;)
        {
            daq.trigger(1);
            const auto data = daq.read();
            std::cerr << "data = " << data[0];
            for (decltype(data.size()) i = 1; i != data.size(); ++i)
                std::cerr << ',' << data[i];
            std::cerr << std::endl;
            const struct ::timespec delay = { 5, 0 };      // 5 seconds
            ::nanosleep(&delay, 0);
        }
    }
    catch (const Keysight::Exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    catch (const Signal::Interrupt& e)
    {
        std::cerr << e.what() << std::endl;
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
