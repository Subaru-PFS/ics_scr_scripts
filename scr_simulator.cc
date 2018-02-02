#include <exception>
#include <iostream>
#include <map>
#include <random>
#include <string>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <ctime>
#include "yaml-cpp/yaml.h"
#include "signal_exception.hh"
#include "command_line.hh"
#include "keys_34972a_34901a_ipc.hh"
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
        // System configuration
        const auto config = YAML::LoadFile(cl.get("--config-file", "system.yaml"));
        const auto keys1_device = cl.get<std::string>("--keys1-device", "keys1");
        const auto keys2_device = cl.get<std::string>("--keys2-device", "keys2");
        const auto keys3_device = cl.get<std::string>("--keys3-device", "keys3");
        const auto smc1_device = cl.get<std::string>("--smc1-device", "smc1");
        const auto smc2_device = cl.get<std::string>("--smc2-device", "smc2");
        const auto period = cl.get<std::time_t>("--period", 1);
        const auto ambient_temperature = cl.get("--ambient-temperature", 10.0);
        const auto facility_temperature = cl.get("--facility-temperature", 5.0);
        std::normal_distribution<> r(0.0, 1.0);
        std::default_random_engine e;
        SMC::HRZIPC smc1("sim_" + smc1_device);
        SMC::HRZIPC smc2("sim_" + smc2_device);
        KEYS::DAQIPC keys1("sim_" + keys1_device);
        KEYS::DAQIPC keys2("sim_" + keys2_device);
        KEYS::DAQIPC keys3("sim_" + keys3_device);
        double& rtd1 = keys3.ref_data().readings[config["scr"]["thermometer_1"]["channel"].as<std::size_t>() - 1];
        double& rtd2 = keys3.ref_data().readings[config["scr"]["thermometer_2"]["channel"].as<std::size_t>() - 1];
        double& rtd3 = keys3.ref_data().readings[config["scr"]["thermometer_3"]["channel"].as<std::size_t>() - 1];
        double& rtd4 = keys3.ref_data().readings[config["scr"]["thermometer_4"]["channel"].as<std::size_t>() - 1];
        double& rtd5 = keys3.ref_data().readings[config["scr"]["thermometer_5"]["channel"].as<std::size_t>() - 1];
        double& rtd6 = keys3.ref_data().readings[config["scr"]["thermometer_6"]["channel"].as<std::size_t>() - 1];
        double& rtd7 = keys3.ref_data().readings[config["scr"]["thermometer_7"]["channel"].as<std::size_t>() - 1];
        double& rtd8 = keys3.ref_data().readings[config["scr"]["thermometer_8"]["channel"].as<std::size_t>() - 1];
        double& rtd9 = keys3.ref_data().readings[config["scr"]["thermometer_9"]["channel"].as<std::size_t>() - 1];
        double& rtd10 = keys3.ref_data().readings[config["scr"]["thermometer_10"]["channel"].as<std::size_t>() - 1];
        struct ::timespec previous_time = { 0, 0 };
        double pv1 = ambient_temperature;
        double pv2 = ambient_temperature;
        rtd1 = ambient_temperature;
        rtd2 = ambient_temperature;
        rtd3 = ambient_temperature;
        rtd4 = ambient_temperature;
        rtd5 = ambient_temperature;
        rtd6 = ambient_temperature;
        rtd7 = ambient_temperature;
        rtd8 = ambient_temperature;
        rtd9 = ambient_temperature;
        rtd10 = ambient_temperature;
        keys1.ref_data().readings[config["scr"]["lytron"]["intake_temperature"]["channel"].as<std::size_t>() - 1] = facility_temperature;
        keys1.ref_data().readings[config["sps"]["lytron"]["intake_temperature"]["channel"].as<std::size_t>() - 1] = facility_temperature;
        keys2.ref_data().readings[config["electronics_rack"]["manifold"]["intake_temperature"]["channel"].as<std::size_t>() - 1] = facility_temperature;
        keys2.ref_data().readings[config["electronics_rack"]["manifold"]["return_1_temperature"]["channel"].as<std::size_t>() - 1] = facility_temperature;
        keys2.ref_data().readings[config["electronics_rack"]["manifold"]["return_2_temperature"]["channel"].as<std::size_t>() - 1] = facility_temperature;
        keys2.ref_data().readings[config["electronics_rack"]["manifold"]["return_3_temperature"]["channel"].as<std::size_t>() - 1] = facility_temperature;
        keys2.ref_data().readings[config["electronics_rack"]["manifold"]["return_4_temperature"]["channel"].as<std::size_t>() - 1] = facility_temperature;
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
                pv1 = heat_transfer(sv, pv1, (1e-1 + 1e-2 * r(e)) * elapsed_time_in_seconds);
            }
            else
            {
                // not running
                pv1 = heat_transfer(ambient_temperature, pv1, (1e-2 + 1e-3 * r(e)) * elapsed_time_in_seconds);
            }
            rtd1 = heat_transfer(pv1, rtd1, (1e-2 + 1e-3 * r(e)) * elapsed_time_in_seconds);
            rtd2 = heat_transfer(pv1, rtd2, (1e-2 + 1e-3 * r(e)) * elapsed_time_in_seconds);
            rtd3 = heat_transfer(pv1, rtd3, (1e-2 + 1e-3 * r(e)) * elapsed_time_in_seconds);
            rtd4 = heat_transfer(pv1, rtd4, (1e-2 + 1e-3 * r(e)) * elapsed_time_in_seconds);
            rtd5 = heat_transfer(pv1, rtd5, (1e-2 + 1e-3 * r(e)) * elapsed_time_in_seconds);
            rtd6 = heat_transfer(pv1, rtd6, (1e-2 + 1e-3 * r(e)) * elapsed_time_in_seconds);
            rtd7 = heat_transfer(pv1, rtd7, (1e-2 + 1e-3 * r(e)) * elapsed_time_in_seconds);
            rtd8 = heat_transfer(pv1, rtd8, (1e-2 + 1e-3 * r(e)) * elapsed_time_in_seconds);
            rtd9 = heat_transfer(pv1, rtd9, (1e-2 + 1e-3 * r(e)) * elapsed_time_in_seconds);
            rtd10 = heat_transfer(pv1, rtd10, (1e-2 + 1e-3 * r(e)) * elapsed_time_in_seconds);
            smc1.ref_data().registers[0x0000] = static_cast<std::uint16_t>(static_cast<std::int16_t>(std::round(1e1 * pv1)));
            keys2.ref_data().readings[config["scr"]["manifold"]["intake_temperature"]["channel"].as<std::size_t>() - 1] = pv1;
            keys2.ref_data().readings[config["scr"]["manifold"]["return_1_temperature"]["channel"].as<std::size_t>() - 1] = pv1;
            keys2.ref_data().readings[config["scr"]["manifold"]["return_2_temperature"]["channel"].as<std::size_t>() - 1] = pv1;
            keys2.ref_data().readings[config["scr"]["manifold"]["return_3_temperature"]["channel"].as<std::size_t>() - 1] = pv1;
            keys2.ref_data().readings[config["scr"]["manifold"]["return_4_temperature"]["channel"].as<std::size_t>() - 1] = pv1;
            if (smc2.ref_data().registers[0x0004] & 0x0001)
            {
                // running
                const auto sv = 1e-1 * static_cast<std::int16_t>(smc2.ref_data().registers[0x000b]);
                pv2 = heat_transfer(sv, pv2, (1e-1 + 1e-2 * r(e)) * elapsed_time_in_seconds);
            }
            else
            {
                // not running
                pv2 = heat_transfer(ambient_temperature, pv2, (1e-2 + 1e-3 * r(e)) * elapsed_time_in_seconds);
            }
            smc2.ref_data().registers[0x0000] = static_cast<std::uint16_t>(static_cast<std::int16_t>(std::round(1e1 * pv2)));
            keys2.ref_data().readings[config["sps"]["manifold"]["supply_1_temperature"]["channel"].as<std::size_t>() - 1] = pv2;
            keys2.ref_data().readings[config["sps"]["manifold"]["supply_2_temperature"]["channel"].as<std::size_t>() - 1] = pv2;
            keys2.ref_data().readings[config["sps"]["manifold"]["supply_3_temperature"]["channel"].as<std::size_t>() - 1] = pv2;
            keys2.ref_data().readings[config["sps"]["manifold"]["supply_4_temperature"]["channel"].as<std::size_t>() - 1] = pv2;
            keys2.ref_data().readings[config["sps"]["manifold"]["return_1_temperature"]["channel"].as<std::size_t>() - 1] = pv2;
            keys2.ref_data().readings[config["sps"]["manifold"]["return_2_temperature"]["channel"].as<std::size_t>() - 1] = pv2;
            keys2.ref_data().readings[config["sps"]["manifold"]["return_3_temperature"]["channel"].as<std::size_t>() - 1] = pv2;
            keys2.ref_data().readings[config["sps"]["manifold"]["return_4_temperature"]["channel"].as<std::size_t>() - 1] = pv2;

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
