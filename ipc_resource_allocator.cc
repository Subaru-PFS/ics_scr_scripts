#include "keysight_34972a_34901a_ipc.hh"
#include "smc_hrz_ipc.hh"
#include "eaton_pdu_ipc.hh"
#include "smc_ccs_ipc.hh"

int
main()
{
    KEYS::DAQIPC keys1("keysight1");
    KEYS::DAQIPC keys2("keysight2");
    KEYS::DAQIPC sim_keys1("sim_keysight1");
    KEYS::DAQIPC sim_keys2("sim_keysight2");
    ETN::PDUIPC etn1("eaton1");
    ETN::PDUIPC etn2("eaton2");
    ETN::PDUIPC sim_etn1("sim_eaton1");
    ETN::PDUIPC sim_etn2("sim_eaton2");
    SMC::HRZIPC smc1("smc1");
    SMC::HRZIPC smc2("smc2");
    SMC::HRZIPC sim_smc1("sim_smc1");
    SMC::HRZIPC sim_smc2("sim_smc2");
    SMC::CCSIPC ccs("ccs");
    return 0;
}
