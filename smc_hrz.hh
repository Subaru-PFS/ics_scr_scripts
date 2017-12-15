#ifndef SMC_HRZ_HH_
#define SMC_HRZ_HH_

#include <string>
#include <vector>
#include <cstdint>
#include "smc_modbus.hh"

namespace SMC
{

class HRZThermoChiller
{
public:
    HRZThermoChiller(
        const std::string& host, const std::string& port, std::uint8_t slave);
    HRZThermoChiller(const HRZThermoChiller&) = delete;
    HRZThermoChiller& operator=(const HRZThermoChiller&) = delete;
    HRZThermoChiller(HRZThermoChiller&&) = delete;
    HRZThermoChiller& operator=(HRZThermoChiller&&) = delete;
    //~HRZThermoChiller() = default;
    std::int16_t discharge_temperature();
    std::int16_t discharge_flow_rate();
    std::int16_t discharge_pressure();
    std::int16_t electrical_resistance();
    std::uint16_t status_flag();
    std::uint16_t alarm_flag_1();
    std::uint16_t alarm_flag_2();
    void set_temperature(std::int16_t temperature);
    std::int16_t set_temperature();
    void set_flow_rate(std::int16_t flow_rate);
    std::int16_t set_flow_rate();
    bool run_state();
    void run_start();
    void run_stop();
    bool auto_purge_state();
    void auto_purge_start();
    void auto_purge_stop();
    std::vector<std::uint16_t> read_registers(std::uint16_t address, std::vector<std::uint16_t>::size_type quantity);
private:
    // HRZ only supports command 0x17 (write & read);
    // read_register_ and write_register_ will call MODBUS::read_write_registers
    // with quantity of write and read, respectively, set to zero
    std::uint16_t read_register_(std::uint16_t address);
    void write_register_(std::uint16_t address, std::uint16_t data);
#if 0
    void write_registers_(std::uint16_t address, const std::vector<std::uint16_t>& data);
#endif
    MODBUS modbus_;
    std::uint8_t slave_;
};

}       // namespace SMC

#include "smc_hrz.icc"

#endif  // !SMC_HRZ_HH_
