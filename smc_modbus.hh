#ifndef SMC_MODBUS_HH_
#define SMC_MODBUS_HH_

#include <string>
#include <vector>
#include <cstdint>
#include <ctime>
#include "socket.hh"

namespace SMC
{

class MODBUS
{
public:
    static const std::time_t TIMEOUT = 2;
    MODBUS(const std::string& host, const std::string& port, std::time_t timeout = TIMEOUT);
    MODBUS(const MODBUS&) = delete;
    MODBUS& operator=(const MODBUS&) = delete;
    MODBUS(MODBUS&&) = delete;
    MODBUS& operator=(MODBUS&&) = delete;
    //~MODBUS() = default;
    // read from a single register
    std::uint16_t read_register(
        std::uint8_t slave,
        std::uint16_t address);
    // read from multiple registers
    std::vector<std::uint16_t> read_registers(
        std::uint8_t slave,
        std::uint16_t address,
        std::vector<std::uint16_t>::size_type quantity);
    // write to a single register
    void write_register(
        std::uint8_t slave,
        std::uint16_t address,
        std::uint16_t data);
    // write to multiple registers
    void write_registers(
        std::uint8_t slave,
        std::uint16_t address,
        const std::vector<std::uint16_t>& data);
    // write to multiple registers and read from multiple registers
    std::vector<std::uint16_t> read_write_registers(
        std::uint8_t slave,
        std::uint16_t read_address,
        std::vector<std::uint16_t>::size_type read_quantity,
        std::uint16_t address,
        const std::vector<std::uint16_t>& data);
private:
    void send_(const std::vector<std::uint8_t>& srtu);
    std::vector<std::uint8_t> recv_();
    static char hex2asc_(std::uint8_t hex);
    static std::uint8_t asc2hex_(char asc);
    static std::uint8_t lrc_(const std::uint8_t* begin, const std::uint8_t* end);
    static std::string encode_srtu_(const std::vector<std::uint8_t>& srtu);
    static std::vector<std::uint8_t> decode_srtu_(const std::string& message);
    net::socket_address<net::TCPIPv6> a_;
    net::socket<net::TCPIPv6> s_;
};

}       // namespace SMC

#include "smc_modbus.icc"

#endif  // !SMC_MODBUS_HH_
