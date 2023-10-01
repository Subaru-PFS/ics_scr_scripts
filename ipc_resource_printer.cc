#include <iostream>
#include "command_line.hh"
#include "keys_34972a_34901a_ipc.hh"
#include "smc_hrz_ipc.hh"
#include "etn_pdu_ipc.hh"
#include "scr_tcs1_ipc.hh"
#include "scr_tcs_ipc.hh"
#include "mhs_enu_ipc.hh"
#include "edgetech_htpb_ipc.hh"
#include "scr_rhc_ipc.hh"

int
main(int argc, char** argv)
{
    const CommandLine cl(argc, argv);
    if (cl.find("--keys1") != -1)
    {
        KEYS::IPC::DAQ ipc("keys1");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "readings =";
        for (const auto& reading: ipc.ref_data().readings)
            std::cerr << ' ' << reading;
        std::cerr << std::endl;
    }
    if (cl.find("--keys2") != -1)
    {
        KEYS::IPC::DAQ ipc("keys2");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "readings =";
        for (const auto& reading: ipc.ref_data().readings)
            std::cerr << ' ' << reading;
        std::cerr << std::endl;
    }
    if (cl.find("--keys3") != -1)
    {
        KEYS::IPC::DAQ ipc("keys3");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "readings =";
        for (const auto& reading: ipc.ref_data().readings)
            std::cerr << ' ' << reading;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-keys1") != -1)
    {
        KEYS::IPC::DAQ ipc("sim_keys1");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "readings =";
        for (const auto& reading: ipc.ref_data().readings)
            std::cerr << ' ' << reading;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-keys2") != -1)
    {
        KEYS::IPC::DAQ ipc("sim_keys2");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "readings =";
        for (const auto& reading: ipc.ref_data().readings)
            std::cerr << ' ' << reading;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-keys3") != -1)
    {
        KEYS::IPC::DAQ ipc("sim_keys3");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "readings =";
        for (const auto& reading: ipc.ref_data().readings)
            std::cerr << ' ' << reading;
        std::cerr << std::endl;
    }
    if (cl.find("--etn1") != -1)
    {
        ETN::IPC::PDU ipc("etn1");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "states =";
        for (const auto& state: ipc.ref_data().states)
            std::cerr << ' ' << state;
        std::cerr << std::endl;
    }
    if (cl.find("--etn2") != -1)
    {
        ETN::IPC::PDU ipc("etn2");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "states =";
        for (const auto& state: ipc.ref_data().states)
            std::cerr << ' ' << state;
        std::cerr << std::endl;
    }
    if (cl.find("--etn3") != -1)
    {
        ETN::IPC::PDU ipc("etn3");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "states =";
        for (const auto& state: ipc.ref_data().states)
            std::cerr << ' ' << state;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-etn1") != -1)
    {
        ETN::IPC::PDU ipc("sim_etn1");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "states =";
        for (const auto& state: ipc.ref_data().states)
            std::cerr << ' ' << state;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-etn2") != -1)
    {
        ETN::IPC::PDU ipc("sim_etn2");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "states =";
        for (const auto& state: ipc.ref_data().states)
            std::cerr << ' ' << state;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-etn3") != -1)
    {
        ETN::IPC::PDU ipc("sim_etn3");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "states =";
        for (const auto& state: ipc.ref_data().states)
            std::cerr << ' ' << state;
        std::cerr << std::endl;
    }
    if (cl.find("--smc1") != -1)
    {
        SMC::IPC::HRZ ipc("smc1");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "registerss =";
        for (const auto& register_: ipc.ref_data().registers)
            std::cerr << ' ' << register_;
        std::cerr << std::endl;
    }
    if (cl.find("--smc2") != -1)
    {
        SMC::IPC::HRZ ipc("smc2");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "registerss =";
        for (const auto& register_: ipc.ref_data().registers)
            std::cerr << ' ' << register_;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-smc1") != -1)
    {
        SMC::IPC::HRZ ipc("sim_smc1");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "registerss =";
        for (const auto& register_: ipc.ref_data().registers)
            std::cerr << ' ' << register_;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-smc2") != -1)
    {
        SMC::IPC::HRZ ipc("sim_smc2");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "registerss =";
        for (const auto& register_: ipc.ref_data().registers)
            std::cerr << ' ' << register_;
        std::cerr << std::endl;
    }
    if (cl.find("--tcs1") != -1)
    {
        SCR::IPC::TCS1 ipc("tcs1");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "process_value = " << ipc.ref_data().process_value << std::endl
                  << "setpoint_value = " << ipc.ref_data().setpoint_value << std::endl
                  << "offset_value = " << ipc.ref_data().offset_value << std::endl
                  << "control_value = " << ipc.ref_data().control_value << std::endl
                  << "proportional_gain = " << ipc.ref_data().proportional_gain << std::endl
                  << "integral_gain = " << ipc.ref_data().integral_gain << std::endl
                  << "derivative_gain = " << ipc.ref_data().derivative_gain << std::endl
                  << "integral_limit = " << ipc.ref_data().integral_limit << std::endl
                  << "control_lower_limit = " << ipc.ref_data().control_lower_limit << std::endl
                  << "control_upper_limit = " << ipc.ref_data().control_upper_limit << std::endl
                  << "sampling_interval = " << ipc.ref_data().sampling_interval << std::endl
                  << "system_state = " << static_cast<long>(ipc.ref_data().system_state) << std::endl
                  << "process_value_weights =";
        for (const auto& weight: ipc.ref_data().process_value_weights)
            std::cerr << ' ' << weight;
        std::cerr << std::endl;
    }
    if (cl.find("--tcs2") != -1 || cl.find("--tcs") != -1)
    {
        SCR::IPC::TCS ipc("tcs");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "process_value = " << ipc.ref_data().process_value << std::endl
                  << "setpoint_value = " << ipc.ref_data().setpoint_value << std::endl
                  << "offset_value = " << ipc.ref_data().offset_value << std::endl
                  << "control_value = " << ipc.ref_data().control_value << std::endl
                  << "proportional_gain = " << ipc.ref_data().proportional_gain << std::endl
                  << "integral_gain = " << ipc.ref_data().integral_gain << std::endl
                  << "derivative_gain = " << ipc.ref_data().derivative_gain << std::endl
                  << "integral_limit = " << ipc.ref_data().integral_limit << std::endl
                  << "control_lower_limit = " << ipc.ref_data().control_lower_limit << std::endl
                  << "control_upper_limit = " << ipc.ref_data().control_upper_limit << std::endl
                  << "error_deadband = " << ipc.ref_data().error_deadband << std::endl
                  << "error_transition_band = " << ipc.ref_data().error_transition_band << std::endl
                  << "sampling_interval = " << ipc.ref_data().sampling_interval << std::endl
                  << "system_state = " << static_cast<long>(ipc.ref_data().system_state) << std::endl
                  << "process_value_weights =";
        for (const auto& weight: ipc.ref_data().process_value_weights)
            std::cerr << ' ' << weight;
        std::cerr << std::endl;
    }
    if (cl.find("--enu1") != -1)
    {
        MHS::IPC::ENU ipc("enu1");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "temps =";
        for (const auto& temp: ipc.ref_data().temps)
            std::cerr << ' ' << temp;
        std::cerr << std::endl;
    }
    if (cl.find("--enu2") != -1)
    {
        MHS::IPC::ENU ipc("enu2");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "temps =";
        for (const auto& temp: ipc.ref_data().temps)
            std::cerr << ' ' << temp;
        std::cerr << std::endl;
    }
    if (cl.find("--enu3") != -1)
    {
        MHS::IPC::ENU ipc("enu3");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "temps =";
        for (const auto& temp: ipc.ref_data().temps)
            std::cerr << ' ' << temp;
        std::cerr << std::endl;
    }
    if (cl.find("--enu4") != -1)
    {
        MHS::IPC::ENU ipc("enu4");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "temps =";
        for (const auto& temp: ipc.ref_data().temps)
            std::cerr << ' ' << temp;
        std::cerr << std::endl;
    }
    if (cl.find("--htpb1") != -1)
    {
        Edgetech::IPC::HTPB ipc("htpb1");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "readings =";
        for (const auto& reading: ipc.ref_data().readings)
            std::cerr << ' ' << reading;
        std::cerr << std::endl;
    }
    if (cl.find("--sim-htpb1") != -1)
    {
        Edgetech::IPC::HTPB ipc("sim_htpb1");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "readings =";
        for (const auto& reading: ipc.ref_data().readings)
            std::cerr << ' ' << reading;
        std::cerr << std::endl;
    }
    if (cl.find("--rhc") != -1)
    {
        SCR::IPC::RHC ipc("rhc");
        std::cerr << "timestamp = {" << ipc.ref_data().timestamp.tv_sec << ", " << ipc.ref_data().timestamp.tv_nsec << "}" << std::endl
                  << "process_variable = " << ipc.ref_data().process_variable << std::endl
                  << "upper_threshold = " << ipc.ref_data().upper_threshold << std::endl
                  << "lower_threshold = " << ipc.ref_data().lower_threshold << std::endl
                  << "valve_state = " << static_cast<long>(ipc.ref_data().valve_state) << std::endl
                  << "system_state = " << static_cast<long>(ipc.ref_data().system_state) << std::endl;
    }
    return 0;
}
