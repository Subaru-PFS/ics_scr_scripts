#ifndef EATON_EPDU_HH_
#define EATON_EPDU_HH_

#include <string>
#include <type_traits>
#include <vector>
#include <cstddef>
#include <cstdint>
#include <ctime>
#include "socket.hh"

namespace Eaton
{

template<std::size_t N>
class EPDU
{
public:
    static const std::time_t TIMEOUT = 2;
    template<typename = typename std::enable_if<1 <= N && N <= 32>::type>
    EPDU(const std::string& host, const std::string& port, std::time_t timeout = TIMEOUT);
    EPDU(const EPDU&) = delete;
    EPDU& operator=(const EPDU&) = delete;
    EPDU(EPDU&&) = delete;
    EPDU& operator=(EPDU&&) = delete;
    //~EPDU() = default;
    bool get_state(std::size_t outlet);
    std::uint32_t get_state();
    void turn_on(std::size_t outlet, std::int32_t delay = 0);
    void turn_off(std::size_t outlet, std::int16_t delay = 0);
    void set_state(std::size_t outlet, bool state);
    void set_state(std::uint32_t state);
private:
    void send_(std::string /*copy*/ command);
    std::vector<std::string> receive_();
    void skip_(const char* eom);
    net::socket_address<net::TCPIPv6> a_;
    net::socket<net::TCPIPv6> s_;
};

}       // namespace Eaton

#include "eaton_epdu.icc"

#endif  // !EATON_EPDU_HH_
