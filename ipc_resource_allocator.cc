#include "keysight_34972a_34901a_ipc.hh"
#include "smc_hrz_ipc.hh"
#include "eaton_epdu_ipc.hh"
#include "smc_ccs_ipc.hh"

int
main()
{
    Keysight::DAQIPC keys1("keysight1");
    Keysight::DAQIPC keys2("keysight2");
    Keysight::DAQIPC sim_keys1("sim_keysight1");
    Keysight::DAQIPC sim_keys2("sim_keysight2");
    Eaton::EPDUIPC eaton1("eaton1");
    Eaton::EPDUIPC eaton2("eaton2");
    SMC::HRZIPC smc1("smc1");
    SMC::HRZIPC smc2("smc2");
    SMC::HRZIPC sim_smc1("sim_smc1");
    SMC::HRZIPC sim_smc2("sim_smc2");
    SMC::CCSIPC ccs("ccs");
    return 0;
}
