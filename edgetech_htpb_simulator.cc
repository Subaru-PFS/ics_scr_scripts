#include <functional>
#include <iostream>
#include <memory>
#include <string>
#include <thread>
#include <utility>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include "yaml-cpp/yaml.h"
#include "socket_exception.hh"
#include "socket.hh"
#include "command_line.hh"
#include "edgetech_htpb_ipc.hh"

void
server(std::unique_ptr<net::socket<net::TCPIPv6> >&& s, const std::string& device)
{
    try
    {
        Edgetech::IPC::HTPB ipc("sim_" + device);
        for (;;)
        {
            const struct ::timespec delay = { std::rand() / ((RAND_MAX + 1L) / 6), 0 };
            std::cerr << "server: delay = " << delay.tv_sec << std::endl;
            ::clock_nanosleep(CLOCK_REALTIME, 0, &delay, 0);
            const char* format = "\n\rDP\370C=%.2f,AT\370C=%.2f,%%RH=%.2f";
            const auto dp = ipc.ref_data().readings[0];
            const auto at = ipc.ref_data().readings[1];
            const auto rh = ipc.ref_data().readings[2];
            const auto size = std::snprintf(nullptr, 0, format, dp, at, rh);
            std::string response(size + 1, ' ');
            std::snprintf(&response[0], size + 1, format, dp, at, rh);
            response.erase(size);
            std::cerr << "server: response = \"" << response << "\"" << std::endl;
            s->write(response);
            char c;
            s->recvn(&c, 1, MSG_PEEK);
        }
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
        const auto device = cl.get("--device", "htpb1");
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
            std::unique_ptr<net::socket<net::TCPIPv6> > s(new net::socket<net::TCPIPv6>(s0.accept()));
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
