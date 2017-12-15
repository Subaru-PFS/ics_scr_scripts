#ifndef SMC_HRS_HH_
#define SMC_HRS_HH_

#include <string>
#include <vector>
#include <cstdint>
#include "smc_modbus.hh"

namespace SMC
{

class HRSThermoChiller
{
public:
    HRSThermoChiller(
        const std::string& host, const std::string& port, std::uint8_t slave);
    HRSThermoChiller(const HRSThermoChiller&) = delete;
    HRSThermoChiller& operator=(const HRSThermoChiller&) = delete;
    HRSThermoChiller(HRSThermoChiller&&) = delete;
    HRSThermoChiller& operator=(HRSThermoChiller&&) = delete;
    //~HRSThermoChiller() = default;
    std::int16_t discharge_temperature();
    std::int16_t discharge_pressure();
    std::int16_t electrical_resistivity();
    std::uint16_t status_flag_1();
    std::uint16_t status_flag_2();
    std::uint16_t alarm_flag_1();
    std::uint16_t alarm_flag_2();
    std::uint16_t alarm_flag_3();
    void set_temperature(std::int16_t temperature);
    std::int16_t set_temperature();
    bool run_state();
    void run_start();
    void run_stop();
    std::vector<std::uint16_t> read_registers(std::uint16_t address, std::vector<std::uint16_t>::size_type quantity);
private:
    MODBUS modbus_;
    std::uint8_t slave_;
};

}       // namespace SMC

#include "smc_hrs.icc"

#endif  // !SMC_HRS_HH_
