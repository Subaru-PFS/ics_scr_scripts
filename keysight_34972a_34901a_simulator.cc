#include <iostream>
#include <memory>
#include <string>
#include <thread>
#include <utility>
#include <cstddef>
#include "socket_exception.hh"
#include "socket.hh"
#include "command_line.hh"
#include "ini_parser.hh"
#include "keysight_34972a_34901a_ipc.hh"
#include "keysight_exception.hh"

void
server(std::unique_ptr<net::socket<net::TCPIPv6> >&& s, const std::string& device, std::size_t count)
{
    try
    {
        Keysight::DAQIPC ipc("sim_" + device);
        for (;;)
        {
            const std::string message = s->readline();
            std::cerr << "server: message = " << message << std::endl;
            if (message == "READ?")
            {
                std::string response;
                if (count > 0)
                {
                    response = std::to_string(ipc.ref_data().readings[0]);
                    for (std::size_t i = 1; i < count; ++i)
                        response += "," + std::to_string(ipc.ref_data().readings[i]);
                }
                response += '\n';
                std::cerr << "server: response = " << response;
                s->write(response);
            }
        }
    }
    catch (const Keysight::Exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    catch (const net::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
}

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        // System configuration
        std::unique_ptr<IniParser> system_ini(
            new IniParser(cl.get("--configuration", "system.ini").c_str()));
        const auto device = cl.get("--device", "keysight1");
        const auto port = system_ini->get<std::string>(device, "port");
        const auto count = cl.get<std::size_t>("--count", 20);
        // System configuration file is no longer needed
        system_ini.reset();
        net::socket_address<net::TCPIPv6> a(("0.0.0.0:" + port).c_str(), AI_PASSIVE);
        net::socket<net::TCPIPv6> s0;
        const int f = 1;
        s0.setsockopt(SOL_SOCKET, SO_REUSEADDR, &f, sizeof (f));
        s0.bind(a);
        s0.listen(1);
        for (;;)
        {
            std::unique_ptr<net::socket<net::TCPIPv6> > s(
                new net::socket<net::TCPIPv6>(s0.accept()));
            s->setsockopt(SOL_SOCKET, SO_KEEPALIVE, &f, sizeof (f));
            std::thread t(server, std::move(s), std::ref(device), count);
            t.detach();
        }
    }
    catch (const net::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
