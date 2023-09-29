#include <iostream>
#include <memory>
#include <regex>
#include <sstream>
#include <string>
#include <thread>
#include <type_traits>
#include <utility>
#include <cstdint>
#include "yaml-cpp/yaml.h"
#include "socket_exception.hh"
#include "socket.hh"
#include "command_line.hh"
#include "etn_pdu_ipc.hh"
#include "etn_exception.hh"

template<std::size_t N, typename = typename std::enable_if<1 <= N && N <= 16>::type>
void
server(std::unique_ptr<net::socket<net::TCPIPv6> >&& s, const std::string& device)
{
    try
    {
        ETN::IPC::PDU ipc("sim_" + device);
        auto send = [&s](const std::string& m){
            std::cerr << m;
            s->sendn(m.c_str(), m.size(), MSG_NOSIGNAL);
        };
        auto sendline = [&s](const std::string& m){
            std::cerr << m << std::endl;
            s->sendn(m.c_str(), m.size(), MSG_NOSIGNAL);
            const std::uint8_t eom[] = { 0x0d, 0x0a };
            s->sendn(eom, 2, MSG_NOSIGNAL);
        };
        auto sendmsg = [&s](const std::string& m){
            std::cerr << m << std::endl;
            s->sendn(m.c_str(), m.size(), MSG_NOSIGNAL);
            const std::uint8_t eom[] = { 0x0d, 0x00, 0x0d, 0x0a };
            s->sendn(eom, 4, MSG_NOSIGNAL);
        };
        sendmsg("\xff\xfb\x01+============================================================================+");
        sendmsg("|                      EATON ePDU Configuration Utility                      |");
        sendmsg("+============================================================================+");
        send("Enter Login: ");
        sendline(s->readline());
        send("Enter Password: ");
        sendline(std::string(s->readline().size(), '*'));
        for (;;)
        {
            send("pdu#0>");
            const std::string message = s->readline();
            sendline(message);
            if (message.substr(0, 3) == "get")
            {
                std::match_results<std::string::const_iterator> w;
                if (std::regex_search(
                        message, w, std::regex(
                            "get\\s+PDU\\.OutletSystem\\.Outlet\\[(.*)\\]\\.PresentStatus\\.SwitchOnOff")))
                {
                    if (w[1] == "x" || w[1] == "X")
                    {
                        const auto& data = ipc.ref_data();
                        std::string response;
                        response.reserve(2 * N - 1);
                        response += data.states[1 - 1] ? "1" : "0";     // outlet 1
                        for (std::size_t outlet = 2; outlet <= N; ++outlet)
                            response += data.states[outlet - 1] ? "|1" : "|0";
                        sendmsg(response);
                    }
                    else
                    {
                        std::istringstream ss(w[1]);
                        std::size_t outlet;
                        ss >> outlet;
                        if (!ss || outlet < 1 || N < outlet)
                        {
                            sendmsg("Error: The parameter in the command is unknown.");
                            continue;
                        }
                        const std::string response = ipc.ref_data().states[outlet - 1] ? "1" : "0";
                        sendmsg(response);
                    }
                }
            }
            else if (message.substr(0, 3) == "set")
            {
                std::match_results<std::string::const_iterator> w;
                if (std::regex_search(
                        message, w, std::regex(
                            "set\\s+PDU\\.OutletSystem\\.Outlet\\[(.*)\\]\\.DelayBeforeShutdown\\s+(.*)")))
                {
                    std::istringstream ss1(w[1]);
                    std::size_t outlet;
                    ss1 >> outlet;
                    if (!ss1 || outlet < 1 || N < outlet)
                    {
                        sendmsg("Error: The parameter in the command is unknown.");
                        continue;
                    }
                    std::istringstream ss2(w[2]);
                    std::int16_t delay;
                    ss2 >> delay;
                    if (!ss2)
                        delay = 0;      // no delay
                    auto f = [&]{ ipc.ref_data().states[outlet - 1] = 0; };
                    if (delay == 0)
                        f();
                    else if (delay > 0)
                        std::thread([&]{ const struct ::timespec t = { delay, 0 }; ::clock_nanosleep(CLOCK_REALTIME, 0, &t, 0); f(); }).detach();
                }
                else if (std::regex_search(
                        message, w, std::regex(
                            "set\\s+PDU\\.OutletSystem\\.Outlet\\[(.*)\\]\\.DelayBeforeStartup\\s+(.*)")))
                {
                    std::istringstream ss1(w[1]);
                    std::size_t outlet;
                    ss1 >> outlet;
                    if (!ss1 || outlet < 1 || N < outlet)
                    {
                        sendmsg("Error: The parameter in the command is unknown.");
                        continue;
                    }
                    std::istringstream ss2(w[2]);
                    std::int32_t delay;
                    ss2 >> delay;
                    if (!ss2)
                        delay = 0;      // no delay
                    auto f = [&]{ ipc.ref_data().states[outlet - 1] = 1; };
                    if (delay == 0)
                        f();
                    else if (delay > 0)
                        std::thread([&]{ const struct ::timespec t = { delay, 0 }; ::clock_nanosleep(CLOCK_REALTIME, 0, &t, 0); f(); }).detach();
                }
            }
        }
    }
    catch (const ETN::Exception& e)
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
        const auto device = cl.get("--device", "etn1");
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
            std::thread t(server<16>, std::move(s), std::ref(device));
            t.detach();
        }
    }
    catch (const net::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
