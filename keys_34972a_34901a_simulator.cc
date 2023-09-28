#include <algorithm>
#include <iostream>
#include <iterator>
#include <memory>
#include <string>
#include <thread>
#include <utility>
#include <vector>
#include <cstddef>
#include "yaml-cpp/yaml.h"
#include "socket_exception.hh"
#include "socket.hh"
#include "command_line.hh"
#include "keys_34972a_34901a_ipc.hh"
#include "keys_34972a_34901a_utility.hh"
#include "keys_exception.hh"

void
server(std::unique_ptr<net::socket<net::TCPIPv6> >&& s, const std::string& device)
{
    try
    {
        KEYS::IPC::DAQ ipc("sim_" + device);
        std::vector<std::size_t> scan_list;
        for (;;)
        {
            const std::string message = s->readline();
            std::cerr << "server: message = " << message << std::endl;
            if (message == "READ?")
            {
                std::string response;
                if (scan_list.size() > 0)
                {
                    response = std::to_string(ipc.ref_data().readings[scan_list[0]]);
                    std::for_each(
                        std::next(scan_list.begin()),
                        scan_list.end(),
                        [&response, &ipc](const auto& i){
                            response += "," + std::to_string(ipc.ref_data().readings[i]);
                        });
                }
                response += '\n';
                std::cerr << "server: response = " << response;
                s->write(response);
            }
            else if (message == "ROUTE:SCAN:SIZE?" || message == "ROUT:SCAN:SIZE?")
            {
                const auto response = std::to_string(scan_list.size()) + '\n';
                std::cerr << "server: response = " << response;
                s->write(response);
            }
            else if (message == "ROUTE:SCAN?" || message == "ROUT:SCAN?")
            {
                const auto response = KEYS::stringify_scan_list(KEYS::to_channel(scan_list), true) + '\n';
                std::cerr << "server: response = " << response;
                s->write(response);
            }
            else if (!message.compare(0, 10, "ROUTE:SCAN") || !message.compare(0, 9, "ROUT:SCAN"))
            {
                scan_list = KEYS::to_index(KEYS::unstringify_scan_list(message));
                std::cerr << "server: scan_list = ";
                if (scan_list.size() > 0)
                {
                    std::cerr << scan_list[0];
                    std::for_each(
                        std::next(scan_list.begin()),
                        scan_list.end(),
                        [](const auto& i){
                            std::cerr << ',' << i;
                        });
                }
                std::cerr << std::endl;
            }
        }
    }
    catch (const KEYS::Exception& e)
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
        const auto config = YAML::LoadFile(cl.get("--config-file", "system_config.yml"));
        const auto device = cl.get("--device", "keys1");
        const auto port = cl.get("--port", config[device]["port"].as<std::string>());
        // System configuration file is no longer needed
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
            std::thread t(server, std::move(s), std::ref(device));
            t.detach();
        }
    }
    catch (const net::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
