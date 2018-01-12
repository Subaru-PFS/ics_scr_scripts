#ifndef SMC_CCS_IPC_HH_
#define SMC_CCS_IPC_HH_

#ifdef PYTHON_BINDING
#  include <array>
#endif
#include <iostream>
#include <string>
#include <cstdint>
#include <ctime>
#include "boost/interprocess/ipc/message_queue.hpp"
#include "boost/interprocess/managed_shared_memory.hpp"

namespace SMC
{
#if 0
}
#endif

enum struct CCSStateId
    : std::int32_t
{
    OPEN_LOOP = 1,
    CLOSED_LOOP = 2
};

std::ostream& operator<<(std::ostream& os, CCSStateId id);

enum struct CCSCommandId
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
    RUN_STOP = 12
};

std::ostream& operator<<(std::ostream& os, CCSCommandId id);

struct CCSCommand
{
    CCSCommandId id;
    std::int32_t idata;
    double data;
};

struct CCSData
{
    std::time_t timestamp;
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
    CCSStateId system_state;
    std::int32_t pad_;
};

#ifdef PYTHON_BINDING


struct PyCCSData
{
    std::time_t timestamp;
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
};

#endif

class CCSIPC
{
public:
    explicit CCSIPC(const std::string& name);
    CCSIPC(const CCSIPC&) = delete;
    CCSIPC& operator=(const CCSIPC&) = delete;
    CCSIPC(CCSIPC&&) = delete;
    CCSIPC& operator=(CCSIPC&&) = delete;
    //~CCSIPC() = default;
    bool enqueue_command(const CCSCommand& command, unsigned int priority = 0);
    bool dequeue_command(CCSCommand& command, unsigned int& priority);
#ifdef PYTHON_BINDING
    PyCCSData copy_data() const;
#else
    CCSData& ref_data();
    const CCSData& ref_data() const;
#endif
private:
    static constexpr const char* SHARED_MEMORY_NAME = "PFS_IPC";
    static constexpr boost::interprocess::managed_shared_memory::size_type SHARED_MEMORY_SIZE = 1 << 12;    // bytes
    static constexpr boost::interprocess::message_queue::size_type MESSAGE_QUEUE_SIZE = 64; // number of messages
    boost::interprocess::managed_shared_memory m_;
    boost::interprocess::message_queue q_;
    CCSData* p_;
};

}       // namespace SMC

#include "smc_ccs_ipc.icc"

#endif  // !SMC_CCS_IPC_HH_
