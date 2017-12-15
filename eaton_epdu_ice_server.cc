#include <atomic>
#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <tuple>
#include <vector>
#include <cstddef>
#include <cstdint>
#include <ctime>
#include "boost/thread.hpp"
#include "boost/thread/sync_bounded_queue.hpp"

#include "Ice/Ice.h"
#include "eaton_epdu_ice.hh"

#include "signal_exception.hh"
#include "socket_exception.hh"
#include "command_line.hh"
#include "ini_parser.hh"
#include "eaton_exception.hh"
#include "eaton_epdu.hh"

namespace shared
{

// Eaton ePDU state
std::atomic<std::uint32_t> state;
boost::sync_bounded_queue<std::tuple<std::string, std::size_t> > command_queue(32);

}       // namespace shared

namespace Eaton
{

class EPDU16IceI
    : public EPDU16Ice
{
public:
    virtual bool get_state(int outlet, const Ice::Current&) const override;
    virtual int get_states(const Ice::Current&) const override;
    virtual void turn_on(int outlet, const Ice::Current&) override;
    virtual void turn_off(int outlet, const Ice::Current&) override;
    virtual void set_state(int outlet, bool state, const Ice::Current&) override;
    virtual void set_states(int states, const Ice::Current&) override;
};

bool
EPDU16IceI::get_state(int outlet, const Ice::Current&) const
{
    if (outlet < 1 || 16 < outlet)
        throw Error("Outlet parameter out of range");
    return !!(shared::state.load() & (1 << (outlet - 1)));
}

int
EPDU16IceI::get_states(const Ice::Current&) const
{
    return static_cast<int>(shared::state.load());
}

void
EPDU16IceI::turn_on(int outlet, const Ice::Current&)
{
    if (outlet < 1 || 16 < outlet)
        throw Error("Outlet parameter out of range");
    shared::command_queue.nonblocking_push_back(std::make_tuple("turn_on", outlet));
}

void
EPDU16IceI::turn_off(int outlet, const Ice::Current&)
{
    if (outlet < 1 || 16 < outlet)
        throw Error("Outlet parameter out of range");
    shared::command_queue.nonblocking_push_back(std::make_tuple("turn_off", outlet));
}

void
EPDU16IceI::set_state(int outlet, bool state, const Ice::Current&)
{
    if (outlet < 1 || 16 < outlet)
        throw Error("Outlet parameter out of range");
    shared::command_queue.nonblocking_push_back(std::make_tuple(state ? "turn_on" : "turn_off", outlet));
}

void
EPDU16IceI::set_states(int states, const Ice::Current&)
{
    if (states < 0 || (1 << 16) - 1 < states)
        throw Error("States parameter out of range");
    shared::command_queue.nonblocking_push_back(std::make_tuple("set_states", states));
}

}       // namespace Eaton

void
server(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    const auto port = cl.get("--port", "55515");
    try
    {
        Ice::CommunicatorHolder communicator(argc, argv);
        auto adapter = communicator->createObjectAdapterWithEndpoints("EPDU16Adapter", ("default -p " + port).c_str());
        auto servant = std::make_shared<Eaton::EPDU16IceI>();
        adapter->add(servant, Ice::stringToIdentity("EPDU16"));
        adapter->activate();
        communicator->waitForShutdown();
    }
    catch (const Ice::Exception& e)
    {
        std::cerr << e << std::endl;
    }
    catch (const std::exception& e)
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
        const auto period = cl.get<std::time_t>("--period", 5);
        const auto device = cl.get("--device", "eaton1");
        const auto address = system_ini->get<std::string>(device, "address");
        const auto port = system_ini->get<std::string>(device, "port");
        // System configuration file is no longer needed
        system_ini.reset();
        boost::thread server_thread(server, argc, argv);
        for (;;)
        {
            try
            {
                Eaton::EPDU<16> epdu(address, port);
                __BeginSignalExceptionTryContext1(SIGINT)
                const struct ::timespec delay = { 0, period > 0 ? 100000000 : 0 };
                const std::size_t nquanta = period > 0 ? 10 * period : 1;
                std::size_t quantum = 0;
                for (;;)
                {
                    if (quantum == 0)
                    {
                        struct ::timespec t;
                        ::clock_gettime(CLOCK_REALTIME, &t);
                        const auto s = epdu.get_state();
                        shared::state.store(s);
                        std::cerr << t.tv_sec << ' ' << t.tv_nsec << ' ' << s << std::endl;
                    }
                    ++quantum;
                    if (quantum == nquanta)
                        quantum = 0;
                    std::tuple<std::string, std::size_t> command;
                    while (shared::command_queue.nonblocking_pull_front(command) == boost::queue_op_status::success)
                    {
                        std::cerr << "command = (" << std::get<0>(command) << ", " << std::get<1>(command) << ")" << std::endl;
                        if (std::get<0>(command) == "turn_on")
                            epdu.turn_on(std::get<1>(command));
                        else if (std::get<0>(command) == "turn_off")
                            epdu.turn_off(std::get<1>(command));
                        else if (std::get<0>(command) == "set_states")
                            epdu.set_state(static_cast<std::uint32_t>(std::get<1>(command)));
                    }
                    ::nanosleep(&delay, 0);
                }
            }
            catch (const Eaton::Exception& e)
            {
                std::cerr << e.what() << std::endl;
            }
            catch (const net::exception& e)
            {
                std::cerr << e.what() << std::endl;
            }
            catch (const Signal::Interrupt& e)
            {
                std::cerr << e.what() << std::endl;
                break;
            }
            const struct ::timespec restart_delay = { period, 0 };
            ::nanosleep(&restart_delay, 0);
        }
        ::pthread_cancel(server_thread.native_handle());
        ::pthread_join(server_thread.native_handle(), 0);
    }
    catch (const std::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
