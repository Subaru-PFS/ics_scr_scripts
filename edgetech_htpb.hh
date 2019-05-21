#ifndef EDGETECH_HTPB_HH_
#define EDGETECH_HTPB_HH_

#include <array>
#include <string>
#include <cstddef>
#include <ctime>
#include "socket.hh"

namespace Edgetech
{
#if 0
}
#endif

class HTPB
{
public:
    static constexpr long TIMEOUT = 500;        // ms
    HTPB(const std::string& host, const std::string& port, long timeout = TIMEOUT);
    HTPB(const HTPB&) = delete;
    HTPB& operator=(const HTPB&) = delete;
    HTPB(HTPB&&) = delete;
    HTPB& operator=(HTPB&&) = delete;
    //~HTPB() = default;
    std::array<double, 3> get_data();
private:
    net::socket_address<net::TCPIPv6> a_;
    struct ::timeval tv_;
};

}       // namespace Edgetech

#include "edgetech_htpb.icc"

#endif  // !EDGETECH_HTPB_HH_
