#ifndef KEYSIGHT_34972A_34901A_HH_
#define KEYSIGHT_34972A_34901A_HH_

#include <string>
#include <vector>
#include <cstddef>
#include <ctime>
#include "keysight_scpi.hh"

namespace Keysight
{
#if 0
}
#endif

class DAQ
{
public:
    static const std::time_t TIMEOUT = 2;
    DAQ(const std::string& host, const std::string& port, std::time_t timeout = TIMEOUT);
    DAQ(const DAQ&) = delete;
    DAQ& operator=(const DAQ&) = delete;
    DAQ(DAQ&&) = delete;
    DAQ& operator=(DAQ&&) = delete;
    //~DAQ() = default;
    void query(const std::string& command, std::string& value);
    template<typename T> void query(const std::string& command, T& value);
    template<typename T> T query(const std::string& command);
    template<typename T> void query(const std::string& command, std::vector<T>& value_seq);
    void execute(const std::string& command);
    void trigger(std::size_t count = 1);
    std::vector<double> read();
private:
    SCPI scpi_;
};

}       // namespace Keysight

#include "keysight_34972a_34901a.icc"

#endif  // !KEYSIGHT_34972A_34901A_HH_
