#include <iostream>
#include "command_line.hh"
#include "keysight_34972a_34901a_ipc.hh"
#include "smc_hrz_ipc.hh"
#include "eaton_pdu_ipc.hh"
#include "smc_ccs_ipc.hh"

int
main(int argc, char** argv)
{
    const CommandLine cl(argc, argv);
    if (cl.find("--keysight1") != -1)
    {
        KEYS::DAQIPC keys1("keysight1");
        std::cerr << "timestamp = " << keys1.ref_data().timestamp << std::endl
                  << "readings =";
        for (const auto& reading: keys1.ref_data().readings)
            std::cerr << ' ' << reading;
        std::cerr << std::endl;
    }
    if (cl.find("--keysight2") != -1)
    {
        KEYS::DAQIPC keys2("keysight2");
        std::cerr << "timestamp = " << keys2.ref_data().timestamp << std::endl
                  << "readings =";
        for (const auto& reading: keys2.ref_data().readings)
            std::cerr << ' ' << reading;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-keysight1") != -1)
    {
        KEYS::DAQIPC keys1("sim_keysight1");
        std::cerr << "timestamp = " << keys1.ref_data().timestamp << std::endl
                  << "readings =";
        for (const auto& reading: keys1.ref_data().readings)
            std::cerr << ' ' << reading;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-keysight2") != -1)
    {
        KEYS::DAQIPC keys2("sim_keysight2");
        std::cerr << "timestamp = " << keys2.ref_data().timestamp << std::endl
                  << "readings =";
        for (const auto& reading: keys2.ref_data().readings)
            std::cerr << ' ' << reading;
        std::cerr << std::endl;
    }
    if (cl.find("--eaton1") != -1)
    {
        ETN::PDUIPC etn1("eaton1");
        std::cerr << "timestamp = " << etn1.ref_data().timestamp << std::endl
                  << "states =";
        for (const auto& state: etn1.ref_data().states)
            std::cerr << ' ' << state;
        std::cerr << std::endl;
    }
    if (cl.find("--eaton2") != -1)
    {
        ETN::PDUIPC etn2("eaton2");
        std::cerr << "timestamp = " << etn2.ref_data().timestamp << std::endl
                  << "states =";
        for (const auto& state: etn2.ref_data().states)
            std::cerr << ' ' << state;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-eaton1") != -1)
    {
        ETN::PDUIPC etn1("sim_eaton1");
        std::cerr << "timestamp = " << etn1.ref_data().timestamp << std::endl
                  << "states =";
        for (const auto& state: etn1.ref_data().states)
            std::cerr << ' ' << state;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-eaton2") != -1)
    {
        ETN::PDUIPC etn2("sim_eaton2");
        std::cerr << "timestamp = " << etn2.ref_data().timestamp << std::endl
                  << "states =";
        for (const auto& state: etn2.ref_data().states)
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
    if (cl.find("--ccs") != -1)
    {
        SMC::CCSIPC ccs("ccs");
        std::cerr << "timestamp = " << ccs.ref_data().timestamp << std::endl
                  << "process_value = " << ccs.ref_data().process_value << std::endl
                  << "setpoint_value = " << ccs.ref_data().setpoint_value << std::endl
                  << "offset_value = " << ccs.ref_data().offset_value << std::endl
                  << "control_value = " << ccs.ref_data().control_value << std::endl
                  << "proportional_gain = " << ccs.ref_data().proportional_gain << std::endl
                  << "integral_gain = " << ccs.ref_data().integral_gain << std::endl
                  << "derivative_gain = " << ccs.ref_data().derivative_gain << std::endl
                  << "integral_limit = " << ccs.ref_data().integral_limit << std::endl
                  << "back_calculation_gain = " << ccs.ref_data().back_calculation_gain << std::endl
                  << "control_limit = " << ccs.ref_data().control_limit << std::endl
                  << "control_hysteresis = " << ccs.ref_data().control_hysteresis << std::endl
                  << "sampling_interval = " << ccs.ref_data().sampling_interval << std::endl
                  << "system_state = " << static_cast<int>(ccs.ref_data().system_state) << std::endl
                  << "pad_ = " << ccs.ref_data().pad_ << std::endl;
    }
    return 0;
}
