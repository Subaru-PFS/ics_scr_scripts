#include <iostream>
#include "command_line.hh"
#include "keys_34972a_34901a_ipc.hh"
#include "smc_hrz_ipc.hh"
#include "etn_pdu_ipc.hh"
#include "scr_tcs_ipc.hh"
#include "mhs_enu_ipc.hh"

int
main(int argc, char** argv)
{
    const CommandLine cl(argc, argv);
    if (cl.find("--keys1") != -1)
    {
        KEYS::DAQIPC keys1("keys1");
        std::cerr << "timestamp = " << keys1.ref_data().timestamp << std::endl
                  << "readings =";
        for (const auto& reading: keys1.ref_data().readings)
            std::cerr << ' ' << reading;
        std::cerr << std::endl;
    }
    if (cl.find("--keys2") != -1)
    {
        KEYS::DAQIPC keys2("keys2");
        std::cerr << "timestamp = " << keys2.ref_data().timestamp << std::endl
                  << "readings =";
        for (const auto& reading: keys2.ref_data().readings)
            std::cerr << ' ' << reading;
        std::cerr << std::endl;
    }
    if (cl.find("--keys3") != -1)
    {
        KEYS::DAQIPC keys3("keys3");
        std::cerr << "timestamp = " << keys3.ref_data().timestamp << std::endl
                  << "readings =";
        for (const auto& reading: keys3.ref_data().readings)
            std::cerr << ' ' << reading;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-keys1") != -1)
    {
        KEYS::DAQIPC keys1("sim_keys1");
        std::cerr << "timestamp = " << keys1.ref_data().timestamp << std::endl
                  << "readings =";
        for (const auto& reading: keys1.ref_data().readings)
            std::cerr << ' ' << reading;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-keys2") != -1)
    {
        KEYS::DAQIPC keys2("sim_keys2");
        std::cerr << "timestamp = " << keys2.ref_data().timestamp << std::endl
                  << "readings =";
        for (const auto& reading: keys2.ref_data().readings)
            std::cerr << ' ' << reading;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-keys3") != -1)
    {
        KEYS::DAQIPC keys3("sim_keys3");
        std::cerr << "timestamp = " << keys3.ref_data().timestamp << std::endl
                  << "readings =";
        for (const auto& reading: keys3.ref_data().readings)
            std::cerr << ' ' << reading;
        std::cerr << std::endl;
    }
    if (cl.find("--etn1") != -1)
    {
        ETN::PDUIPC etn1("etn1");
        std::cerr << "timestamp = " << etn1.ref_data().timestamp << std::endl
                  << "states =";
        for (const auto& state: etn1.ref_data().states)
            std::cerr << ' ' << state;
        std::cerr << std::endl;
    }
    if (cl.find("--etn2") != -1)
    {
        ETN::PDUIPC etn2("etn2");
        std::cerr << "timestamp = " << etn2.ref_data().timestamp << std::endl
                  << "states =";
        for (const auto& state: etn2.ref_data().states)
            std::cerr << ' ' << state;
        std::cerr << std::endl;
    }
    if (cl.find("--etn3") != -1)
    {
        ETN::PDUIPC etn3("etn3");
        std::cerr << "timestamp = " << etn3.ref_data().timestamp << std::endl
                  << "states =";
        for (const auto& state: etn3.ref_data().states)
            std::cerr << ' ' << state;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-etn1") != -1)
    {
        ETN::PDUIPC etn1("sim_etn1");
        std::cerr << "timestamp = " << etn1.ref_data().timestamp << std::endl
                  << "states =";
        for (const auto& state: etn1.ref_data().states)
            std::cerr << ' ' << state;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-etn2") != -1)
    {
        ETN::PDUIPC etn2("sim_etn2");
        std::cerr << "timestamp = " << etn2.ref_data().timestamp << std::endl
                  << "states =";
        for (const auto& state: etn2.ref_data().states)
            std::cerr << ' ' << state;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-etn3") != -1)
    {
        ETN::PDUIPC etn3("sim_etn3");
        std::cerr << "timestamp = " << etn3.ref_data().timestamp << std::endl
                  << "states =";
        for (const auto& state: etn3.ref_data().states)
            std::cerr << ' ' << state;
        std::cerr << std::endl;
    }
    if (cl.find("--smc1") != -1)
    {
        SMC::HRZIPC smc1("smc1");
        std::cerr << "timestamp = " << smc1.ref_data().timestamp << std::endl
                  << "registerss =";
        for (const auto& register_: smc1.ref_data().registers)
            std::cerr << ' ' << register_;
        std::cerr << std::endl;
    }
    if (cl.find("--smc2") != -1)
    {
        SMC::HRZIPC smc2("smc2");
        std::cerr << "timestamp = " << smc2.ref_data().timestamp << std::endl
                  << "registerss =";
        for (const auto& register_: smc2.ref_data().registers)
            std::cerr << ' ' << register_;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-smc1") != -1)
    {
        SMC::HRZIPC smc1("sim_smc1");
        std::cerr << "timestamp = " << smc1.ref_data().timestamp << std::endl
                  << "registerss =";
        for (const auto& register_: smc1.ref_data().registers)
            std::cerr << ' ' << register_;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-smc2") != -1)
    {
        SMC::HRZIPC smc2("sim_smc2");
        std::cerr << "timestamp = " << smc2.ref_data().timestamp << std::endl
                  << "registerss =";
        for (const auto& register_: smc2.ref_data().registers)
            std::cerr << ' ' << register_;
        std::cerr << std::endl;
    }
    if (cl.find("--tcs") != -1)
    {
        SCR::TCSIPC tcs("tcs");
        std::cerr << "timestamp = " << tcs.ref_data().timestamp << std::endl
                  << "process_value = " << tcs.ref_data().process_value << std::endl
                  << "setpoint_value = " << tcs.ref_data().setpoint_value << std::endl
                  << "offset_value = " << tcs.ref_data().offset_value << std::endl
                  << "control_value = " << tcs.ref_data().control_value << std::endl
                  << "proportional_gain = " << tcs.ref_data().proportional_gain << std::endl
                  << "integral_gain = " << tcs.ref_data().integral_gain << std::endl
                  << "derivative_gain = " << tcs.ref_data().derivative_gain << std::endl
                  << "integral_limit = " << tcs.ref_data().integral_limit << std::endl
                  << "back_calculation_gain = " << tcs.ref_data().back_calculation_gain << std::endl
                  << "control_limit = " << tcs.ref_data().control_limit << std::endl
                  << "control_hysteresis = " << tcs.ref_data().control_hysteresis << std::endl
                  << "sampling_interval = " << tcs.ref_data().sampling_interval << std::endl
                  << "system_state = " << static_cast<int>(tcs.ref_data().system_state) << std::endl
                  << "pad_ = " << tcs.ref_data().pad_ << std::endl;
    }
    if (cl.find("--enu1") != -1)
    {
        MHS::ENUIPC enu1("enu1");
        std::cerr << "timestamp = {" << enu1.ref_data().timestamp.tv_sec << ", " << enu1.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "temps =";
        for (const auto& temp: enu1.ref_data().temps)
            std::cerr << ' ' << temp;
        std::cerr << std::endl;
    }
    if (cl.find("--enu2") != -1)
    {
        MHS::ENUIPC enu2("enu2");
        std::cerr << "timestamp = {" << enu2.ref_data().timestamp.tv_sec << ", " << enu2.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "temps =";
        for (const auto& temp: enu2.ref_data().temps)
            std::cerr << ' ' << temp;
        std::cerr << std::endl;
    }
    if (cl.find("--enu3") != -1)
    {
        MHS::ENUIPC enu3("enu3");
        std::cerr << "timestamp = {" << enu3.ref_data().timestamp.tv_sec << ", " << enu3.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "temps =";
        for (const auto& temp: enu3.ref_data().temps)
            std::cerr << ' ' << temp;
        std::cerr << std::endl;
    }
    if (cl.find("--enu4") != -1)
    {
        MHS::ENUIPC enu4("enu4");
        std::cerr << "timestamp = {" << enu4.ref_data().timestamp.tv_sec << ", " << enu4.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "temps =";
        for (const auto& temp: enu4.ref_data().temps)
            std::cerr << ' ' << temp;
        std::cerr << std::endl;
    }
    return 0;
}
