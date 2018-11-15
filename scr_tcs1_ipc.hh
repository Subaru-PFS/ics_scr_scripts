#ifndef SCR_TCS1_IPC_HH_
#define SCR_TCS1_IPC_HH_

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

enum struct TCS1StateId
    : std::int32_t
{
    OPEN_LOOP = 1,
    CLOSED_LOOP = 2
};

std::ostream& operator<<(std::ostream& os, TCS1StateId id);

enum struct TCS1CommandId
    : std::int32_t
{
    SETPOINT_VALUE = 1,
    OFFSET_VALUE = 2,
    PROPORTIONAL_GAIN = 3,
    INTEGRAL_GAIN = 4,
    DERIVATIVE_GAIN = 5,
    INTEGRAL_LIMIT = 6,
    BACK_CALCULATION_GAIN = 7,
    CONTROL_LIMIT = 8,
    CONTROL_HYSTERESIS = 9,
    SAMPLING_INTERVAL = 10,
    RUN_START = 11,
    RUN_STOP = 12,
    PROCESS_VALUE_WEIGHT = 13
};

std::ostream& operator<<(std::ostream& os, TCS1CommandId id);

struct TCS1Command
{
    TCS1CommandId id;
    std::int32_t idata;
    double data;
};

std::ostream& operator<<(std::ostream& os, const TCS1Command& command);

struct TCS1Data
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
    double back_calculation_gain;
    double control_limit;
    double control_hysteresis;
    std::time_t sampling_interval;
    TCS1StateId system_state;
    std::int32_t pad_;
    double process_value_weights[32];
};

std::ostream& operator<<(std::ostream& os, const TCS1Data& data);

#ifdef PYTHON_BINDING

struct PyTCS1Data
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
    double back_calculation_gain;
    double control_limit;
    double control_hysteresis;
    std::time_t sampling_interval;
    std::int32_t system_state;
    std::int32_t pad_;
    std::array<double, 32> process_value_weights;
};

#endif

class TCS1IPC
{
public:
    explicit TCS1IPC(const std::string& name);
    TCS1IPC(const TCS1IPC&) = delete;
    TCS1IPC& operator=(const TCS1IPC&) = delete;
    TCS1IPC(TCS1IPC&&) = delete;
    TCS1IPC& operator=(TCS1IPC&&) = delete;
    //~TCS1IPC() = default;
    bool enqueue_command(const TCS1Command& command, unsigned int priority = 0);
    bool dequeue_command(TCS1Command& command, unsigned int& priority);
#ifdef PYTHON_BINDING
    PyTCS1Data* ref_data();
    const PyTCS1Data* ref_data() const;
#else
    TCS1Data& ref_data();
    const TCS1Data& ref_data() const;
#endif
private:
    static constexpr const char* SHARED_MEMORY_NAME = "PFS_IPC";
    static constexpr boost::interprocess::managed_shared_memory::size_type SHARED_MEMORY_SIZE = 1 << 13;    // bytes
    static constexpr boost::interprocess::message_queue::size_type MESSAGE_QUEUE_SIZE = 64; // number of messages
    boost::interprocess::managed_shared_memory m_;
    boost::interprocess::message_queue q_;
    TCS1Data* p_;
};

}       // namespace SCR

#include "scr_tcs1_ipc.icc"

#endif  // !SCR_TCS1_IPC_HH_
