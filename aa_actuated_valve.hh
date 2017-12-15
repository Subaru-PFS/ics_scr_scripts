#ifndef ASSURED_AUTOMATION_ACTUATED_VALVE_HH_
#define ASSURED_AUTOMATION_ACTUATED_VALVE_HH_

#include <string>
#include <tuple>
#include <cstddef>
#include <ctime>
#include "eaton_epdu.hh"

namespace AssuredAutomation
{

template<std::size_t N>
class ActuatedValve
{
public:
    static const std::time_t TIMEOUT = 2;
    template<typename = typename std::enable_if<1 <= N && N <= 16>::type>
    ActuatedValve(const std::string& host, const std::string& port, std::time_t timeout = TIMEOUT);
    ActuatedValve(const ActuatedValve&) = delete;
    ActuatedValve& operator=(const ActuatedValve&) = delete;
    ActuatedValve(ActuatedValve&&) = delete;
    ActuatedValve& operator=(ActuatedValve&&) = delete;
    //~ActuatedValve() = default;
    bool get_valve_state(std::size_t valve);
    bool get_power_state(std::size_t valve);
    std::tuple<bool, bool> get_state(std::size_t valve);
    void set_valve_state(std::size_t valve, bool state);
    void set_power_state(std::size_t valve, bool state);
    void set_state(std::size_t valve, const std::tuple<bool, bool>& state);
private:
    Eaton::EPDU<N << 1> epdu_;
};

}       // namespace AssuredAutomation

#include "aa_actuated_valve.icc"

#endif  // !ASSURED_AUTOMATION_ACTUATED_VALVE_HH_
