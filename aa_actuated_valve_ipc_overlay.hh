#ifndef AA_ACTUATED_VALVE_IPC_OVERLAY_HH_
#define AA_ACTUATED_VALVE_IPC_OVERLAY_HH_

#include <future>
#include <string>
#include <tuple>
#include <cstddef>
#include <ctime>
#include "boost/logic/tribool.hpp"
#include "eaton_pdu_ipc.hh"
#include "keysight_34972a_34901a_ipc.hh"

namespace AA
{
#if 0
}
#endif

class ActuatedValve
{
public:
    static constexpr double THRESHOLD = 10.0;
    static const std::time_t TIMEOUT = 20;
    ActuatedValve(
        const std::tuple<std::string, std::size_t, std::size_t>& etn,
        const std::tuple<std::string, std::size_t, std::size_t>& keys,
        double threshold = THRESHOLD,
        std::time_t timeout = TIMEOUT
        );
    ActuatedValve(const ActuatedValve&) = delete;
    ActuatedValve& operator=(const ActuatedValve&) = delete;
    ActuatedValve(ActuatedValve&&) = delete;
    ActuatedValve& operator=(ActuatedValve&&) = delete;
    //~ActuatedValve() = default;
    bool get_valve_state() const;
    bool get_power_state() const;
    boost::tribool get_limit_state() const;
    std::tuple<bool, bool, boost::tribool> get_state() const;
    void set_valve_state(bool state);
    void set_power_state(bool state);
    void set_state(bool valve_state, bool power_state = true);
    std::future<boost::tribool> close();
    std::future<boost::tribool> open();
private:
    ETN::PDUIPC etn_;
    KEYS::DAQIPC keys_;
    std::size_t i_valve_;
    std::size_t i_power_;
    std::size_t i_cw_;
    std::size_t i_ccw_;
    double threshold_;
    std::time_t timeout_;
};

}       // namespace AA

#include "aa_actuated_valve_ipc_overlay.icc"

#endif  // !AA_ACTUATED_VALVE_IPC_OVERLAY_HH_
