#include <exception>
#include <iostream>
#include <string>
#include <tuple>
#include <cstddef>
#include <ctime>
#include "signal_exception.hh"
#include "command_line.hh"
#include "etn_pdu_ipc.hh"
#include "keys_34972a_34901a_ipc.hh"

template<>
inline std::tuple<std::string, std::string>
CommandLine::get(const std::string& key, const std::tuple<std::string, std::string>& values) const
{
    const auto tokens = get<std::string>(key, "");
    const auto i = tokens.find(',');
    if (i == std::string::npos)
        return values;
    if (tokens.find(',', i + 1) != std::string::npos)
        return values;
    return std::make_tuple(tokens.substr(0, i), tokens.substr(i + 1));
}

template<>
inline std::tuple<std::size_t, std::size_t>
CommandLine::get(const std::string& key, const std::tuple<std::size_t, std::size_t>& values) const
{
    try
    {
        const auto tokens = get(key, std::make_tuple(std::to_string(std::get<0>(values)), std::to_string(std::get<1>(values))));
        return std::make_tuple(std::stoull(std::get<0>(tokens)), std::stoull(std::get<1>(tokens)));
    }
    catch (const std::exception&)
    {
    }
    return values;
}

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        const auto devices = cl.get<std::tuple<std::string, std::string> >("--devices", {"etn1", "keys1"});
        const auto outlets = cl.get<std::tuple<std::size_t, std::size_t> >("--outlets", {1, 9});
        const auto channels = cl.get<std::tuple<std::size_t, std::size_t> >("--channels", {41, 42});
        ETN::IPC::PDU etn("sim_" + std::get<0>(devices));
        KEYS::IPC::DAQ keys("sim_" + std::get<1>(devices));
        // simple state machine (no error state)
        enum FState { INITIAL, CLOSED, OPEN, CLOSING, OPENING };
        FState fstate = INITIAL;
        std::size_t cycle = 0;  // counter to simulate delay
        __BeginSignalExceptionTryContext1(SIGINT)
        for (;;)
        {
            const struct ::timespec tcycle = { 0, 100000000 };      // 100 ms
            const long ncycles = 100;       // simulated delay of ncycles x tcycle (= 10 s)
            const double voff = 0.0;        // simulated voltage for off (V)
            const double von = 120.0;       // simulated voltage for on (V)
            const double vthres = 10.0;     // threshold voltage (V)
            const auto& pdudata = etn.ref_data();
            auto& daqdata = keys.ref_data();
            if (fstate == INITIAL)
            {
                std::cerr << std::get<0>(devices) << '(' << std::get<0>(outlets) << ',' << std::get<1>(outlets)
                          << ")," << std::get<1>(devices) << '(' << std::get<0>(channels)
                          << ',' << std::get<1>(channels) << ')' << std::endl;
                if (daqdata.readings[std::get<1>(channels) - 1] > vthres)
                {
                    std::cerr << "INITIAL -> OPEN" << std::endl;
                    fstate = OPEN;
                    // force cw limit to off
                    daqdata.readings[std::get<0>(channels) - 1] = voff;
                }
                else if (daqdata.readings[std::get<0>(channels) - 1] > vthres)
                {
                    std::cerr << "INITIAL -> CLOSED" << std::endl;
                    fstate = CLOSED;
                }
                else if (pdudata.states[std::get<0>(outlets) - 1])
                {
                    std::cerr << "INITIAL -> OPEN" << std::endl;
                    fstate = OPEN;
                    // turn ccw limit to on
                    daqdata.readings[std::get<1>(channels) - 1] = von;
                }
                else
                {
                    std::cerr << "INITIAL -> CLOSED" << std::endl;
                    fstate = CLOSED;
                    // turn cw limit to on
                    daqdata.readings[std::get<0>(channels) - 1] = von;
                }
                cycle = 0;
            }
            switch (fstate)
            {
            case CLOSED:
                if (pdudata.states[std::get<1>(outlets) - 1] && pdudata.states[std::get<0>(outlets) - 1])
                {
                    std::cerr << "CLOSED -> OPENING" << std::endl;
                    fstate = OPENING;
                    cycle = 0;
                    daqdata.readings[std::get<0>(channels) - 1] = voff;
                }
                break;
            case OPEN:
                if (pdudata.states[std::get<1>(outlets) - 1] && !pdudata.states[std::get<0>(outlets) - 1])
                {
                    std::cerr << "OPEN -> CLOSING" << std::endl;
                    fstate = CLOSING;
                    cycle = 0;
                    daqdata.readings[std::get<1>(channels) - 1] = voff;
                }
                break;
            case CLOSING:
                if (daqdata.readings[std::get<0>(channels) - 1] > vthres)
                {
                    std::cerr << "CLOSING -> CLOSED" << std::endl;
                    fstate = CLOSED;
                    cycle = 0;
                }
                else if (pdudata.states[std::get<1>(outlets) - 1])
                {
                    if (!pdudata.states[std::get<0>(outlets) - 1])
                    {
                        if (++cycle > ncycles)
                        {
                            std::cerr << "CLOSING -> CLOSED" << std::endl;
                            fstate = CLOSED;
                            cycle = 0;
                            daqdata.readings[std::get<0>(channels) - 1] = von;
                        }
                    }
                    else
                    {
                        std::cerr << "CLOSING -> OPENING" << std::endl;
                        fstate = OPENING;
                        cycle = ncycles - cycle;
                    }
                }
                break;
            case OPENING:
                if (daqdata.readings[std::get<1>(channels) - 1] > vthres)
                {
                    std::cerr << "OPENING -> OPEN" << std::endl;
                    fstate = OPEN;
                    cycle = 0;
                }
                else if (pdudata.states[std::get<1>(outlets) - 1])
                {
                    if (pdudata.states[std::get<0>(outlets) - 1])
                    {
                        if (++cycle > ncycles)
                        {
                            std::cerr << "OPENING -> OPEN" << std::endl;
                            fstate = OPEN;
                            cycle = 0;
                            daqdata.readings[std::get<1>(channels) - 1] = von;
                        }
                    }
                    else
                    {
                        std::cerr << "OPENING -> CLOSING" << std::endl;
                        fstate = CLOSING;
                        cycle = ncycles - cycle;
                    }
                }
                break;
            }
            ::clock_nanosleep(CLOCK_REALTIME, 0, &tcycle, 0);
        }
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
