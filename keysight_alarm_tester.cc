#include <exception>
#include <iostream>
#include <memory>
#include <string>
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
        if (cl.find("skip-initialization") == -1)
        {
            scpi.execute("ABORT");
            scpi.execute("CONFIGURE:TEMPERATURE TCOUPLE,J,(@101)");
            scpi.execute("CONFIGURE:VOLTAGE:DC 1,(@102)");
            scpi.execute("ROUTE:SCAN (@102)");
            scpi.execute("CALC:LIMIT:UPPER 0.9,(@102)");
            scpi.execute("CALC:LIMIT:LOWER 0.5,(@102)");
            scpi.execute("CALC:LIMIT:UPPER:STATE ON,(@102)");
            scpi.execute("CALC:LIMIT:LOWER:STATE ON,(@102)");
            //scpi.execute("OUTPUT:ALARM:MODE LATCH");
            scpi.execute("OUTPUT:ALARM:MODE TRACK");
            scpi.execute("OUTPUT:ALARM:SLOPE POSITIVE");
            scpi.execute("FORMAT:READING:ALARM ON");
            scpi.execute("TRIGGER:TIMER 1.0");
            scpi.execute("TRIGGER:SOURCE TIMER");
            scpi.execute("TRIGGER:COUNT INFINITY");
            scpi.execute("INITIATE");
        }
        else
        {
            // remove stale data
            const auto points = scpi.query<int>("DATA:POINTS?");
            if (points > 0)
            {
                std::cerr << "points = " << points << " (stale)" << std::endl;
                scpi.query<std::string>("DATA:REMOVE? " + std::to_string(points));
            }
        }
        __BeginSignalExceptionTryContext1(SIGINT)
        for (;;)
        {
            for (;;)
            {
                const auto points = scpi.query<int>("DATA:POINTS?");
                if (points > 0)
                {
                    if (points > 1)
                    {
                        std::cerr << "points = " << points << " (overrun)" << std::endl;
                        scpi.query<std::string>("DATA:REMOVE? " + std::to_string(points - 1));
                    }
                    break;
                }
                const struct ::timespec delay = { 0, 50000000 };      // 50 ms
                ::nanosleep(&delay, 0);
            }
            const auto value = scpi.query<std::string>("DATA:REMOVE? 1");
            //const auto value = scpi.query<std::string>("R? 1");
            std::cerr << "value,alarm = " << value << std::endl;
        }
    }
    catch (const Signal::Interrupt& e)
    {
        std::cerr << e.what() << std::endl;
    }
    catch (const Keysight::Exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
