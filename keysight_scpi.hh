#ifndef KEYSIGHT_SCPI_HH_
#define KEYSIGHT_SCPI_HH_

#include <string>
#include <vector>
#include <ctime>
#include "socket.hh"

namespace Keysight
{

class SCPI
{
public:
    static const std::time_t TIMEOUT = 2;
    SCPI(const std::string& host, const std::string& port, std::time_t timeout = TIMEOUT);
    SCPI(const SCPI&) = delete;
    SCPI& operator=(const SCPI&) = delete;
    SCPI(SCPI&&) = delete;
    SCPI& operator=(SCPI&&) = delete;
    //~SCPI() = default;
    void query(const std::string& command, std::string& value);
    template<typename T> void query(const std::string& command, T& value);
    template<typename T> T query(const std::string& command);
    template<typename T> void query(const std::string& command, std::vector<T>& value_seq);
    void execute(const std::string& command);
private:
    void send_(const std::string& command);
    std::string receive_();
    net::socket_address<net::TCPIPv6> a_;
    net::socket<net::TCPIPv6> s_;
};

}       // namespace Keysight

#include "keysight_scpi.icc"

#endif  // !KEYSIGHT_SCPI_HH_
