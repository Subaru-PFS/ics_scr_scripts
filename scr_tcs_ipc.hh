#ifndef SCR_TCS_IPC_HH_
#define SCR_TCS_IPC_HH_

#ifdef PYTHON_BINDING
#  include <array>
#endif
#include <iostream>
#include <string>
#include <cstdint>
#include <ctime>
#include "boost/interprocess/ipc/message_queue.hpp"
#include "boost/interprocess/managed_shared_memory.hpp"

namespace SCR
{
#if 0
}
#endif

enum struct TCSStateId
    : std::int32_t
{
    OPEN_LOOP = 1,
    CLOSED_LOOP = 2
};

std::ostream& operator<<(std::ostream& os, TCSStateId id);

enum struct TCSCommandId
    : std::int32_t
{
    SETPOINT_VALUE = 1,
    OFFSET_VALUE = 2,
    PROPORTIONAL_GAIN = 3,
    INTEGRAL_GAIN = 4,
    DERIVATIVE_GAIN = 5,
    INTEGRAL_LIMIT = 6,
    CONTROL_LOWER_LIMIT = 7,
    CONTROL_UPPER_LIMIT = 8,
    ERROR_DEADBAND = 9,
    SAMPLING_INTERVAL = 10,
    RUN_START = 11,
    RUN_STOP = 12,
    PROCESS_VALUE_WEIGHT = 13,
    ERROR_TRANSITION_BAND = 14
};

std::ostream& operator<<(std::ostream& os, TCSCommandId id);

struct TCSCommand
{
    TCSCommandId id;
    std::int32_t idata;
    double data;
};

std::ostream& operator<<(std::ostream& os, const TCSCommand& command);

struct TCSData
{
    struct ::timespec timestamp;
    double process_value;
    double setpoint_value;
    double offset_value;
    double control_value;
    double proportional_gain;
    double integral_gain;
    double derivative_gain;
    double integral_limit;
    double control_lower_limit;
    double control_upper_limit;
    double error_deadband;
    double error_transition_band;
    std::time_t sampling_interval;
    TCSStateId system_state;
    std::int32_t pad_;
    double process_value_weights[20];
};

std::ostream& operator<<(std::ostream& os, const TCSData& data);

#ifdef PYTHON_BINDING

struct PyTCSData
{
    struct ::timespec timestamp;
    double process_value;
    double setpoint_value;
    double offset_value;
    double control_value;
    double proportional_gain;
    double integral_gain;
    double derivative_gain;
    double integral_limit;
    double control_lower_limit;
    double control_upper_limit;
    double error_deadband;
    double error_transition_band;
    std::time_t sampling_interval;
    std::int32_t system_state;
    std::int32_t pad_;
    std::array<double, 20> process_value_weights;
};

#endif

class TCSIPC
{
public:
    explicit TCSIPC(const std::string& name);
    TCSIPC(const TCSIPC&) = delete;
    TCSIPC& operator=(const TCSIPC&) = delete;
    TCSIPC(TCSIPC&&) = delete;
    TCSIPC& operator=(TCSIPC&&) = delete;
    //~TCSIPC() = default;
    bool enqueue_command(const TCSCommand& command, unsigned int priority = 0);
    bool dequeue_command(TCSCommand& command, unsigned int& priority);
#ifdef PYTHON_BINDING
    PyTCSData* ref_data();
    const PyTCSData* ref_data() const;
#else
    TCSData& ref_data();
    const TCSData& ref_data() const;
#endif
private:
    static constexpr const char* SHARED_MEMORY_NAME = "PFS_IPC";
    static constexpr boost::interprocess::managed_shared_memory::size_type SHARED_MEMORY_SIZE = 1 << 13;    // bytes
    static constexpr boost::interprocess::message_queue::size_type MESSAGE_QUEUE_SIZE = 64; // number of messages
    boost::interprocess::managed_shared_memory m_;
    boost::interprocess::message_queue q_;
    TCSData* p_;
};

}       // namespace SCR

#include "scr_tcs_ipc.icc"

#endif  // !SCR_TCS_IPC_HH_
