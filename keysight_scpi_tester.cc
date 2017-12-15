#include <exception>
#include <iostream>
#include <memory>
#include <ctime>
#include "command_line.hh"
#include "ini_parser.hh"
#include "signal_exception.hh"
#include "keysight_exception.hh"
#include "keysight_scpi.hh"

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
        Keysight::SCPI scpi(address, port);
        //scpi.execute("CONFIGURE:TEMPERATURE TCOUPLE,J,(@101:120)");
        //scpi.execute("ROUTE:SCAN (@101:120)");
        scpi.execute("CONFIGURE:TEMPERATURE TCOUPLE,J,(@101)");
        scpi.execute("ROUTE:SCAN (@101)");
        __BeginSignalExceptionTryContext1(SIGINT)
        for (;;)
        {
            scpi.execute("TRIGGER:COUNT 1");
            const auto temperature = scpi.query<double>("READ?");
            std::cerr << "temperature = " << temperature << " C" << std::endl;
            //const auto temperature = scpi.query<std::vector<double> >("READ?");
            //std::cerr << "temperature = " << temperature[0] << " C" << std::endl;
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
