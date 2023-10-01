#include "keys_34972a_34901a_ipc.hh"
#include "smc_hrz_ipc.hh"
#include "etn_pdu_ipc.hh"
#include "scr_tcs1_ipc.hh"
#include "scr_tcs_ipc.hh"
#include "mhs_enu_ipc.hh"
#include "edgetech_htpb_ipc.hh"
#include "scr_rhc_ipc.hh"

int
main()
{
    KEYS::IPC::DAQ keys1("keys1");
    KEYS::IPC::DAQ keys2("keys2");
    KEYS::IPC::DAQ keys3("keys3");
    KEYS::IPC::DAQ sim_keys1("sim_keys1");
    KEYS::IPC::DAQ sim_keys2("sim_keys2");
    KEYS::IPC::DAQ sim_keys3("sim_keys3");
    ETN::IPC::PDU etn1("etn1");
    ETN::IPC::PDU etn2("etn2");
    ETN::IPC::PDU etn3("etn3");
    ETN::IPC::PDU sim_etn1("sim_etn1");
    ETN::IPC::PDU sim_etn2("sim_etn2");
    ETN::IPC::PDU sim_etn3("sim_etn3");
    SMC::IPC::HRZ smc1("smc1");
    SMC::IPC::HRZ smc2("smc2");
    SMC::IPC::HRZ sim_smc1("sim_smc1");
    SMC::IPC::HRZ sim_smc2("sim_smc2");
    SCR::IPC::TCS1 tcs1("tcs1");
    SCR::IPC::TCS tcs("tcs");
    MHS::IPC::ENU enu1("enu1");
    MHS::IPC::ENU enu2("enu2");
    MHS::IPC::ENU enu3("enu3");
    MHS::IPC::ENU enu4("enu4");
    Edgetech::IPC::HTPB htpb1("htpb1");
    SCR::IPC::RHC rhc("rhc");
    return 0;
}
