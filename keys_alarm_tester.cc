#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <ctime>
#include "yaml-cpp/yaml.h"
#include "command_line.hh"
#include "signal_exception.hh"
#include "keys_exception.hh"
#include "keys_scpi.hh"

int
main(int argc, char** argv)
{
    const CommandLine cl(argc, argv);
    try
    {
        // System configuration
        const auto config = YAML::LoadFile(cl.get("--config-file", "system_config.yml"));
        const auto device = cl.get("--device", "keys1");
        const auto address = cl.get("--address", config[device]["address"].as<std::string>());
        const auto port = cl.get("--port", config[device]["port"].as<std::string>());
        // System configuration file is no longer needed
        KEYS::SCPI scpi(address, port);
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
                ::clock_nanosleep(CLOCK_REALTIME, 0, &delay, 0);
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
