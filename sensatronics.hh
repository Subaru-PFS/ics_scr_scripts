#ifndef SENSATRONICS_HH_
#define SENSATRONICS_HH_

#include <array>
#include <string>
#include <type_traits>
#include <cstddef>
#include <ctime>
#include "socket.hh"

namespace Sensatronics
{
#if 0
}
#endif

template<std::size_t N>
class U
{
public:
    static const std::time_t TIMEOUT = 2;
    template<typename = typename std::enable_if<N == 4 || N == 16>::type>
    explicit U(const std::string& host, std::time_t timeout = TIMEOUT);
    U(const U&) = delete;
    U& operator=(const U&) = delete;
    U(U&&) = delete;
    U& operator=(U&&) = delete;
    //~U() = default;
    std::array<double, N> get_data();
private:
    net::socket_address<net::TCPIPv6> a_;
    struct ::timeval tv_;
};

typedef U<4> U4;
typedef U<16> U16;

}       // namespace Sensatronics

#include "sensatronics.icc"

#endif  // !SENSATRONICS_HH_
