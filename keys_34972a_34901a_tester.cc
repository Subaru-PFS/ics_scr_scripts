#include <exception>
#include <iostream>
#include <memory>
#include <ctime>
#include "yaml-cpp/yaml.h"
#include "command_line.hh"
#include "signal_exception.hh"
#include "keys_exception.hh"
#include "keys_34972a_34901a.hh"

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
        KEYS::DAQ daq(address, port);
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
            ::clock_nanosleep(CLOCK_REALTIME, 0, &delay, 0);
        }
    }
    catch (const KEYS::Exception& e)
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
