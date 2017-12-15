#ifndef SMC_MODBUS_MASTER_HH_
#define SMC_MODBUS_MASTER_HH_

#include <memory>
#include <string>
#include <vector>
#include <cstdint>
#include "socket.hh"

namespace SMC
{

class MODBUSm
{
public:
    MODBUSm(std::unique_ptr<net::socket<net::TCPIPv6> >&& s);
    MODBUSm(const MODBUSm&) = delete;
    MODBUSm& operator=(const MODBUSm&) = delete;
    MODBUSm(MODBUSm&& other);
    MODBUSm& operator=(MODBUSm&& other);
    //~MODBUSm();
    void send(const std::vector<std::uint8_t>& rtu);
    std::vector<std::uint8_t> recv();
private:
    static char hex2asc_(std::uint8_t hex);
    static std::uint8_t asc2hex_(char asc);
    static std::uint8_t lrc_(const std::uint8_t* begin, const std::uint8_t* end);
    static std::string encode_rtu_(std::vector<std::uint8_t> /*copy*/ rtu);
    static std::vector<std::uint8_t> decode_rtu_(const std::string& message);
    std::unique_ptr<net::socket<net::TCPIPv6> > s_;
};

}       // namespace SMC

#include "smc_modbus_master.icc"

#endif  // !SMC_MODBUS_MASTER_HH_
