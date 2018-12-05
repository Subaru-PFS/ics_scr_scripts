#include <exception>
#include <iostream>
#include <random>
#include <string>
#include <cmath>
#include <cstddef>
#include <ctime>
#include "yaml-cpp/yaml.h"
#include "signal_exception.hh"
#include "command_line.hh"
#include "keys_34972a_34901a_ipc.hh"
#include "mhs_enu_ipc.hh"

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
heat_transfer(double t, double dt, double te, double t0)
{
    // t  last body temperature
    // dt elapsed time since last temperature measurement
    // te environmental temperature
    // t0 characteristic time constant
    return te + (t - te) * std::exp(- dt / t0);
}

}       // namespace

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        // System configuration
        const auto config = YAML::LoadFile(cl.get("--config-file", "system_config.yml"));
        const auto enu1_device = cl.get<std::string>("--enu1-device", "enu1");
        const auto enu2_device = cl.get<std::string>("--enu2-device", "enu2");
        const auto enu3_device = cl.get<std::string>("--enu3-device", "enu3");
        const auto enu4_device = cl.get<std::string>("--enu4-device", "enu4");
        const auto keys3_device = cl.get<std::string>("--keys3-device", "keys3");
        const auto period = cl.get<std::time_t>("--period", 1);
        const auto ambient_temperature = cl.get("--ambient-temperature", 10.0);
        const auto enu1_time_constant = cl.get("--enu1-time-constant", 14400.0);
        const auto enu2_time_constant = cl.get("--enu2-time-constant", 14400.0);
        const auto enu3_time_constant = cl.get("--enu3-time-constant", 14400.0);
        const auto enu4_time_constant = cl.get("--enu4-time-constant", 14400.0);
        std::normal_distribution<> r(0.0, 1.0);
        std::default_random_engine e;
        MHS::ENUIPC enu1(enu1_device);
        MHS::ENUIPC enu2(enu2_device);
        MHS::ENUIPC enu3(enu3_device);
        MHS::ENUIPC enu4(enu4_device);
        KEYS::DAQIPC keys3(keys3_device);
        double& tc1 = keys3.ref_data().readings[config["scr"]["thermometer_1"]["channel"].as<std::size_t>() - 1];
        double& tc2 = keys3.ref_data().readings[config["scr"]["thermometer_2"]["channel"].as<std::size_t>() - 1];
        double& tc3 = keys3.ref_data().readings[config["scr"]["thermometer_3"]["channel"].as<std::size_t>() - 1];
        double& tc4 = keys3.ref_data().readings[config["scr"]["thermometer_4"]["channel"].as<std::size_t>() - 1];
        double& tc5 = keys3.ref_data().readings[config["scr"]["thermometer_5"]["channel"].as<std::size_t>() - 1];
        double& tc6 = keys3.ref_data().readings[config["scr"]["thermometer_6"]["channel"].as<std::size_t>() - 1];
        double& tc7 = keys3.ref_data().readings[config["scr"]["thermometer_7"]["channel"].as<std::size_t>() - 1];
        double& tc8 = keys3.ref_data().readings[config["scr"]["thermometer_8"]["channel"].as<std::size_t>() - 1];
        double& tc9 = keys3.ref_data().readings[config["scr"]["thermometer_9"]["channel"].as<std::size_t>() - 1];
        double& tc10 = keys3.ref_data().readings[config["scr"]["thermometer_10"]["channel"].as<std::size_t>() - 1];
        double& tc11 = keys3.ref_data().readings[config["scr"]["thermometer_11"]["channel"].as<std::size_t>() - 1];
        double& tc12 = keys3.ref_data().readings[config["scr"]["thermometer_12"]["channel"].as<std::size_t>() - 1];
        double& tc13 = keys3.ref_data().readings[config["scr"]["thermometer_13"]["channel"].as<std::size_t>() - 1];
        double& tc14 = keys3.ref_data().readings[config["scr"]["thermometer_14"]["channel"].as<std::size_t>() - 1];
        double& tc15 = keys3.ref_data().readings[config["scr"]["thermometer_15"]["channel"].as<std::size_t>() - 1];
        double& tc16 = keys3.ref_data().readings[config["scr"]["thermometer_16"]["channel"].as<std::size_t>() - 1];
        //double& tc17 = keys3.ref_data().readings[config["scr"]["thermometer_17"]["channel"].as<std::size_t>() - 1];
        //double& tc18 = keys3.ref_data().readings[config["scr"]["thermometer_18"]["channel"].as<std::size_t>() - 1];
        //double& tc19 = keys3.ref_data().readings[config["scr"]["thermometer_19"]["channel"].as<std::size_t>() - 1];
        //double& tc20 = keys3.ref_data().readings[config["scr"]["thermometer_20"]["channel"].as<std::size_t>() - 1];
        struct ::timespec previous_time = { 0, 0 };
        for (auto& pv: enu1.ref_data().temps)
            pv = ambient_temperature;
        for (auto& pv: enu2.ref_data().temps)
            pv = ambient_temperature;
        for (auto& pv: enu3.ref_data().temps)
            pv = ambient_temperature;
        for (auto& pv: enu4.ref_data().temps)
            pv = ambient_temperature;
        __BeginSignalExceptionTryContext1(SIGINT)
        for (;;)
        {
            struct ::timespec current_time;
            ::clock_gettime(CLOCK_REALTIME, &current_time);
            if (previous_time.tv_sec == 0 && previous_time.tv_nsec == 0)
                previous_time = current_time;
            const struct ::timespec elapsed_time = current_time - previous_time;
            const double elapsed_time_in_seconds = elapsed_time.tv_sec + 1e-9 * elapsed_time.tv_nsec;

            const auto sv1 = (tc1 + tc2 + tc3 + tc4) / 4.0;
            for (auto& pv: enu1.ref_data().temps)
                pv = heat_transfer(pv, elapsed_time_in_seconds, sv1, enu1_time_constant * (1e0 + 1e-1 * r(e)));
            enu1.ref_data().timestamp = current_time;
            const auto sv2 = (tc5 + tc6 + tc7 + tc8) / 4.0;
            for (auto& pv: enu2.ref_data().temps)
                pv = heat_transfer(pv, elapsed_time_in_seconds, sv2, enu2_time_constant * (1e0 + 1e-1 * r(e)));
            enu2.ref_data().timestamp = current_time;
            const auto sv3 = (tc9 + tc10 + tc11 + tc12) / 4.0;
            for (auto& pv: enu3.ref_data().temps)
                pv = heat_transfer(pv, elapsed_time_in_seconds, sv3, enu3_time_constant * (1e0 + 1e-1 * r(e)));
            enu3.ref_data().timestamp = current_time;
            const auto sv4 = (tc13 + tc14 + tc15 + tc16) / 4.0;
            for (auto& pv: enu4.ref_data().temps)
                pv = heat_transfer(pv, elapsed_time_in_seconds, sv4, enu4_time_constant * (1e0 + 1e-1 * r(e)));
            enu4.ref_data().timestamp = current_time;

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
