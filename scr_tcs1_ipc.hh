#ifndef SCR_TCS1_IPC_HH_
#define SCR_TCS1_IPC_HH_

#ifdef PYTHON_BINDING
#  include <array>
#endif
#include <atomic>
#include <iostream>
#include <string>
#include <variant>
#include <ctime>
#include "boost/interprocess/ipc/message_queue.hpp"
#include "boost/interprocess/managed_shared_memory.hpp"

namespace SCR
{

namespace IPC
{

class TCS1
{
public:
    struct NoOperation
    {
    };
    struct SetpointValue
    {
        double value;

        explicit SetpointValue(double value_);
    };
    struct OffsetValue
    {
        double value;

        explicit OffsetValue(double value_);
    };
    struct ProportionalGain
    {
        double value;

        explicit ProportionalGain(double value_);
    };
    struct IntegralGain
    {
        double value;

        explicit IntegralGain(double value_);
    };
    struct DerivativeGain
    {
        double value;

        explicit DerivativeGain(double value_);
    };
    struct IntegralLimit
    {
        double value;

        explicit IntegralLimit(double value_);
    };
    struct ControlLowerLimit
    {
        double value;

        explicit ControlLowerLimit(double value_);
    };
    struct ControlUpperLimit
    {
        double value;

        explicit ControlUpperLimit(double value_);
    };
    struct SamplingInterval
    {
        long value;

        explicit SamplingInterval(long value_);
    };
    struct RunStart
    {
    };
    struct RunStop
    {
    };
    struct ProcessValueWeight
    {
        long index;
        double value;

        ProcessValueWeight(long index_, double value_);
    };
    using Command =
        std::variant<
            NoOperation,
            SetpointValue,
            OffsetValue,
            ProportionalGain,
            IntegralGain,
            DerivativeGain,
            IntegralLimit,
            ControlLowerLimit,
            ControlUpperLimit,
            SamplingInterval,
            RunStart,
            RunStop,
            ProcessValueWeight
        >;
    enum struct SystemState
        : long
    {
        OPEN_LOOP = 1,
        CLOSED_LOOP = 2
    };
    struct Data
    {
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
        std::time_t sampling_interval;
        SystemState system_state;
        double process_value_weights[80];
        struct ::timespec timestamp;
        std::atomic<long> mutex;
    };
#ifdef PYTHON_BINDING
    struct PyData
    {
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
        std::time_t sampling_interval;
        long system_state;
        std::array<double, 80> process_value_weights;
        struct ::timespec timestamp;
        std::atomic<long> mutex;
    };
#endif
    explicit TCS1(const std::string& name);
    TCS1(const TCS1&) = delete;
    TCS1& operator=(const TCS1&) = delete;
    TCS1(TCS1&&) = delete;
    TCS1& operator=(TCS1&&) = delete;
    //~TCS1() = default;
    bool enqueue_command(const Command& command, unsigned int priority = 0);
    bool dequeue_command(Command& command, unsigned int& priority);
#ifdef PYTHON_BINDING
    PyData* ref_data();
    const PyData* ref_data() const;
#else
    Data& ref_data();
    const Data& ref_data() const;
#endif
private:
    static constexpr const char* SHARED_MEMORY_NAME = "PFS_IPC";
    static constexpr boost::interprocess::managed_shared_memory::size_type SHARED_MEMORY_SIZE = 1 << 13;    // bytes
    static constexpr boost::interprocess::message_queue::size_type MESSAGE_QUEUE_SIZE = 64; // number of messages
    boost::interprocess::managed_shared_memory m_;
    boost::interprocess::message_queue q_;
    Data* p_;
};

std::ostream& operator<<(std::ostream& os, const TCS1::NoOperation&);
std::ostream& operator<<(std::ostream& os, const TCS1::SetpointValue& command);
std::ostream& operator<<(std::ostream& os, const TCS1::OffsetValue& command);
std::ostream& operator<<(std::ostream& os, const TCS1::ProportionalGain& command);
std::ostream& operator<<(std::ostream& os, const TCS1::IntegralGain& command);
std::ostream& operator<<(std::ostream& os, const TCS1::DerivativeGain& command);
std::ostream& operator<<(std::ostream& os, const TCS1::IntegralLimit& command);
std::ostream& operator<<(std::ostream& os, const TCS1::ControlLowerLimit& command);
std::ostream& operator<<(std::ostream& os, const TCS1::ControlUpperLimit& command);
std::ostream& operator<<(std::ostream& os, const TCS1::SamplingInterval& command);
std::ostream& operator<<(std::ostream& os, const TCS1::RunStart&);
std::ostream& operator<<(std::ostream& os, const TCS1::RunStop&);
std::ostream& operator<<(std::ostream& os, const TCS1::ProcessValueWeight& command);
std::ostream& operator<<(std::ostream& os, const TCS1::Command& command);
std::ostream& operator<<(std::ostream& os, const TCS1::SystemState& state);
std::ostream& operator<<(std::ostream& os, const TCS1::Data& data);

}       // namespace IPC

}       // namespace SCR

#include "scr_tcs1_ipc.icc"

#endif  // !SCR_TCS1_IPC_HH_
