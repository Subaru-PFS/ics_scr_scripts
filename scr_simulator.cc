#include <exception>
#include <iostream>
#include <string>
#include <cmath>
#include <cstdint>
#include <ctime>
#include "signal_exception.hh"
#include "command_line.hh"
#include "keysight_34972a_34901a_ipc.hh"
#include "smc_hrz_ipc.hh"

namespace
{

inline struct ::timespec
operator+(const struct ::timespec& lhs, const struct ::timespec& rhs)
{
    struct ::timespec v = { lhs.tv_sec + rhs.tv_sec, lhs.tv_nsec + rhs.tv_nsec };
    while (v.tv_nsec >= 1000000000)
    {
        v.tv_nsec -= 1000000000;
        ++v.tv_sec;
    }
    return v;
}

inline struct ::timespec
operator-(const struct ::timespec& lhs, const struct ::timespec& rhs)
{
    struct ::timespec v = { lhs.tv_sec - rhs.tv_sec, lhs.tv_nsec - rhs.tv_nsec };
    while (v.tv_nsec < 0)
    {
        v.tv_nsec += 1000000000;
        --v.tv_sec;
    }
    return v;
}

inline double
heat_transfer(double t1, double t2, double q2)
{
    // t1 coolant temperature
    // t2 room temperature
    // q2 coefficient
    const auto e = t2 - t1;
    return e < - q2 ? t2 + q2 : q2 < e ? t2 - q2 : t1;
}
    
}       // namespace

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        const auto period = cl.get<std::time_t>("--period", 1);
        const auto ambient_temperature = cl.get("--ambient-temperature", 15.0);
        SMC::HRZIPC smc1("sim_smc1");
        SMC::HRZIPC smc2("sim_smc2");
        SMC::HRZIPC smc3("sim_smc3");
        Keysight::DAQIPC keysight1("sim_keysight1");
        Keysight::DAQIPC keysight2("sim_keysight2");
        Keysight::DAQIPC keysight3("sim_keysight3");
        struct ::timespec previous_time = { 0, 0 };
        double pv1 = ambient_temperature;
        double pv2 = ambient_temperature;
        double pv3 = ambient_temperature;
        double tc1 = ambient_temperature;
        double tc2 = ambient_temperature;
        double tc3 = ambient_temperature;
        __BeginSignalExceptionTryContext1(SIGINT)
        for (;;)
        {
            struct ::timespec current_time;
            ::clock_gettime(CLOCK_REALTIME, &current_time);
            if (previous_time.tv_sec == 0 && previous_time.tv_nsec == 0)
                previous_time = current_time;
            const struct ::timespec elapsed_time = current_time - previous_time;
            const double elapsed_time_in_seconds = elapsed_time.tv_sec + 1e-9 * elapsed_time.tv_nsec;
            if (smc1.ref_data().registers[0x0004] & 0x0001)
            {
                // running
                const auto sv = 1e-1 * static_cast<std::int16_t>(smc1.ref_data().registers[0x000b]);
                pv1 = heat_transfer(sv, pv1, 1e-1 * elapsed_time_in_seconds);
                tc1 = heat_transfer(pv1, tc1, 1e-2 * elapsed_time_in_seconds);
                smc1.ref_data().registers[0x0000] = static_cast<std::uint16_t>(static_cast<std::int16_t>(std::round(1e1 * pv1)));
                keysight1.ref_data().readings[0] = tc1;
                keysight1.ref_data().readings[1] = tc1;
                keysight1.ref_data().readings[2] = tc1;
                keysight1.ref_data().readings[3] = tc1;
            }
            else
            {
                // not running
                tc1 = heat_transfer(ambient_temperature, tc1, 1e-2 * elapsed_time_in_seconds);
                pv1 = heat_transfer(tc1, pv1, 1e-2 * elapsed_time_in_seconds);
                smc1.ref_data().registers[0x0000] = static_cast<std::uint16_t>(static_cast<std::int16_t>(std::round(1e1 * pv1)));
                keysight1.ref_data().readings[0] = tc1;
                keysight1.ref_data().readings[1] = tc1;
                keysight1.ref_data().readings[2] = tc1;
                keysight1.ref_data().readings[3] = tc1;
            }
            if (smc2.ref_data().registers[0x0004] & 0x0001)
            {
                // running
                const auto sv = 1e-1 * static_cast<std::int16_t>(smc2.ref_data().registers[0x000b]);
                pv2 = heat_transfer(sv, pv2, 1e-1 * elapsed_time_in_seconds);
                tc2 = heat_transfer(pv2, tc2, 1e-2 * elapsed_time_in_seconds);
                smc2.ref_data().registers[0x0000] = static_cast<std::uint16_t>(static_cast<std::int16_t>(std::round(1e1 * pv2)));
                keysight2.ref_data().readings[0] = tc2;
                keysight2.ref_data().readings[1] = tc2;
                keysight2.ref_data().readings[2] = tc2;
                keysight2.ref_data().readings[3] = tc2;
            }
            else
            {
                // not running
                tc2 = heat_transfer(ambient_temperature, tc2, 1e-2 * elapsed_time_in_seconds);
                pv2 = heat_transfer(tc2, pv2, 1e-2 * elapsed_time_in_seconds);
                smc2.ref_data().registers[0x0000] = static_cast<std::uint16_t>(static_cast<std::int16_t>(std::round(1e1 * pv2)));
                keysight2.ref_data().readings[0] = tc2;
                keysight2.ref_data().readings[1] = tc2;
                keysight2.ref_data().readings[2] = tc2;
                keysight2.ref_data().readings[3] = tc2;
            }
            if (smc3.ref_data().registers[0x0004] & 0x0001)
            {
                // running
                const auto sv = 1e-1 * static_cast<std::int16_t>(smc3.ref_data().registers[0x000b]);
                pv3 = heat_transfer(sv, pv3, 1e-1 * elapsed_time_in_seconds);
                tc3 = heat_transfer(pv3, tc3, 1e-2 * elapsed_time_in_seconds);
                smc3.ref_data().registers[0x0000] = static_cast<std::uint16_t>(static_cast<std::int16_t>(std::round(1e1 * pv3)));
                keysight3.ref_data().readings[0] = tc3;
                keysight3.ref_data().readings[1] = tc3;
                keysight3.ref_data().readings[2] = tc3;
                keysight3.ref_data().readings[3] = tc3;
            }
            else
            {
                // not running
                tc3 = heat_transfer(ambient_temperature, tc3, 1e-2 * elapsed_time_in_seconds);
                pv3 = heat_transfer(tc3, pv3, 1e-2 * elapsed_time_in_seconds);
                smc3.ref_data().registers[0x0000] = static_cast<std::uint16_t>(static_cast<std::int16_t>(std::round(1e1 * pv3)));
                keysight3.ref_data().readings[0] = tc3;
                keysight3.ref_data().readings[1] = tc3;
                keysight3.ref_data().readings[2] = tc3;
                keysight3.ref_data().readings[3] = tc3;
            }

            previous_time = current_time;
            const struct ::timespec delay = { period, 0 };
            ::nanosleep(&delay, 0);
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
