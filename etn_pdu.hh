#ifndef EATON_PDU_HH_
#define EATON_PDU_HH_

#include <array>
#include <string>
#include <type_traits>
#include <vector>
#include <cstddef>
#include <cstdint>
#include <ctime>
#include "socket.hh"

namespace ETN
{

template<std::size_t N>
class PDU
{
public:
    static const std::time_t TIMEOUT = 2;
    template<typename = typename std::enable_if<1 <= N && N <= 32>::type>
    PDU(const std::string& host, const std::string& port, std::time_t timeout = TIMEOUT);
    PDU(const PDU&) = delete;
    PDU& operator=(const PDU&) = delete;
    PDU(PDU&&) = delete;
    PDU& operator=(PDU&&) = delete;
    //~PDU() = default;
    bool get_state(std::size_t outlet);
    std::uint32_t get_state();
    void turn_on(std::size_t outlet, std::int32_t delay = 0);
    void turn_off(std::size_t outlet, std::int16_t delay = 0);
    void set_state(std::size_t outlet, bool state);
    void set_state(std::uint32_t state);
    int get_startup_state(std::size_t outlet);
    std::array<int, N> get_startup_state();
    void set_startup_state(std::size_t outlet, int state);
    void set_startup_state(const std::array<int, N>& state);
private:
    void send_(std::string /*copy*/ command);
    std::vector<std::string> receive_();
    void skip_(const char* eom);
    net::socket_address<net::TCPIPv6> a_;
    net::socket<net::TCPIPv6> s_;
};

}       // namespace ETN

#include "eaton_pdu.icc"

#endif  // !EATON_PDU_HH_
