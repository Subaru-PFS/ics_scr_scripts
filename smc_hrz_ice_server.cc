#include <atomic>
#include <exception>
#include <iostream>
#include <memory>
#include <string>
#include <tuple>
#include <vector>
#include <cstdint>
#include <ctime>
#include "boost/thread.hpp"
#include "boost/thread/sync_bounded_queue.hpp"

#include "Ice/Ice.h"
#include "smc_hrz_ice.hh"

#include "signal_exception.hh"
#include "socket_exception.hh"
#include "command_line.hh"
#include "ini_parser.hh"
#include "smc_exception.hh"
#include "smc_hrz.hh"

namespace shared
{

// SMC registers
std::atomic<std::uint16_t> registers[16];
boost::sync_bounded_queue<std::tuple<std::string, short> > command_queue(32);

}       // namespace shared

namespace SMC
{

class HRZThermoChillerIceI
    : public HRZThermoChillerIce
{
public:
    virtual short discharge_temperature(const Ice::Current&) const override;
    virtual short discharge_flow_rate(const Ice::Current&) const override;
    virtual short discharge_pressure(const Ice::Current&) const override;
    virtual short status_flag(const Ice::Current&) const override;
    virtual short alarm_flag_1(const Ice::Current&) const override;
    virtual short alarm_flag_2(const Ice::Current&) const override;
    virtual short set_temperature_getter(const Ice::Current&) const override;
    virtual short set_flow_rate_getter(const Ice::Current&) const override;
    virtual bool run_state(const Ice::Current&) const override;
    virtual short_sequence read_registers(short address, short quantity, const Ice::Current&) const override;
    virtual void set_temperature_setter(short temperature, const Ice::Current&) override;
    virtual void set_flow_rate_setter(short flow_rate, const Ice::Current&) override;
    virtual void run_start(const Ice::Current&) override;
    virtual void run_stop(const Ice::Current&) override;
};

short
HRZThermoChillerIceI::discharge_temperature(const Ice::Current&) const
{
    return static_cast<short>(shared::registers[0].load());
}

short
HRZThermoChillerIceI::discharge_flow_rate(const Ice::Current&) const
{
    return static_cast<short>(shared::registers[1].load());
}

short
HRZThermoChillerIceI::discharge_pressure(const Ice::Current&) const
{
    return static_cast<short>(shared::registers[2].load());
}

short
HRZThermoChillerIceI::status_flag(const Ice::Current&) const
{
    return static_cast<short>(shared::registers[4].load());
}

short
HRZThermoChillerIceI::alarm_flag_1(const Ice::Current&) const
{
    return static_cast<short>(shared::registers[5].load());
}

short
HRZThermoChillerIceI::alarm_flag_2(const Ice::Current&) const
{
    return static_cast<short>(shared::registers[6].load());
}

short
HRZThermoChillerIceI::set_temperature_getter(const Ice::Current&) const
{
    return static_cast<short>(shared::registers[11].load());
}

short
HRZThermoChillerIceI::set_flow_rate_getter(const Ice::Current&) const
{
    return static_cast<short>(shared::registers[13].load());
}

bool
HRZThermoChillerIceI::run_state(const Ice::Current&) const
{
    return shared::registers[4].load() & 0x1;
}

short_sequence
HRZThermoChillerIceI::read_registers(short address, short quantity, const Ice::Current&) const
{
    short_sequence registers;
    for (auto i = address; i != address + quantity; ++i)
        registers.push_back(static_cast<short>(shared::registers[i].load()));
    return registers;
}

void
HRZThermoChillerIceI::set_temperature_setter(short temperature, const Ice::Current&)
{
    shared::command_queue.nonblocking_push_back(std::make_tuple("set_temperature", temperature));
}

void
HRZThermoChillerIceI::set_flow_rate_setter(short flow_rate, const Ice::Current&)
{
    shared::command_queue.nonblocking_push_back(std::make_tuple("set_flow_rate", flow_rate));
}

void
HRZThermoChillerIceI::run_start(const Ice::Current&)
{
    shared::command_queue.nonblocking_push_back(std::make_tuple("run_start", 0));
}

void
HRZThermoChillerIceI::run_stop(const Ice::Current&)
{
    shared::command_queue.nonblocking_push_back(std::make_tuple("run_stop", 0));
}

}       // namespace SMC

void
server(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    const auto port = cl.get("--port", "55513");
    try
    {
        Ice::CommunicatorHolder communicator(argc, argv);
        auto adapter = communicator->createObjectAdapterWithEndpoints("HRZThermoChillerAdapter", ("default -p " + port).c_str());
        auto servant = std::make_shared<SMC::HRZThermoChillerIceI>();
        adapter->add(servant, Ice::stringToIdentity("HRZThermoChiller"));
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
        std::unique_ptr<IniParser> ini(
            new IniParser(cl.get("--configuration", "system.ini")));
        const auto period = cl.get<std::time_t>("--period", 5);
        const auto device = cl.get("--device", "smc1");
        const auto address = cl.get("--address", ini->get<std::string>(device, "address"));
        const auto port = cl.get("--port", ini->get<std::string>(device, "port"));
        const auto slave = cl.get("--slave", ini->get<std::uint8_t>(device, "slave"));
        // System configuration file is no longer needed
        ini.reset();
        boost::thread server_thread(server, argc, argv);
        for (;;)
        {
            try
            {
                SMC::HRZThermoChiller smc(address, port, slave);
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
                        const auto registers = smc.read_registers(0x0000, 16);
                        for (auto i = 0; i != 16; ++i)
                            shared::registers[i].store(registers[i]);
                        std::cerr << t.tv_sec << ' ' << t.tv_nsec
                                  << ' ' << registers[0x0000] << ' ' << registers[0x0001]
                                  << ' ' << registers[0x0002] << ' ' << registers[0x0003]
                                  << ' ' << registers[0x0004] << ' ' << registers[0x0005]
                                  << ' ' << registers[0x0006] << ' ' << registers[0x000b]
                                  << ' ' << registers[0x000c] << ' ' << registers[0x000d] << std::endl;
                    }
                    ++quantum;
                    if (quantum == nquanta)
                        quantum = 0;
                    std::tuple<std::string, short> command;
                    while (shared::command_queue.nonblocking_pull_front(command) == boost::queue_op_status::success)
                    {
                        std::cerr << "command = (" << std::get<0>(command) << ", " << std::get<1>(command) << ")" << std::endl;
                        if (std::get<0>(command) == "set_temperature")
                            smc.set_temperature(std::get<1>(command));
                        else if (std::get<0>(command) == "set_flow_rate")
                            smc.set_flow_rate(std::get<1>(command));
                        else if (std::get<0>(command) == "run_start")
                            smc.run_start();
                        else if (std::get<0>(command) == "run_stop")
                            smc.run_stop();
                    }
                    ::nanosleep(&delay, 0);
                }
            }
            catch (const SMC::Exception& e)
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
