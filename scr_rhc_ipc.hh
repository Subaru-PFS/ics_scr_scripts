#ifndef SCR_RHC_IPC_HH_
#define SCR_RHC_IPC_HH_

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

class RHC
{
public:
    struct NoOperation
    {
    };
    struct RunStart
    {
    };
    struct RunStop
    {
    };
    struct UpperThreshold
    {
        double threshold;

        explicit UpperThreshold(double threshold_);
    };
    struct LowerThreshold
    {
        double threshold;

        explicit LowerThreshold(double threshold_);
    };
    struct DryAirOn
    {
    };
    struct DryAirOff
    {
    };
    using Command =
        std::variant<
            NoOperation,
            RunStart,
            RunStop,
            UpperThreshold,
            LowerThreshold,
            DryAirOn,
            DryAirOff
        >;
    enum struct ValveState
        : long
    {
        VALVE_CLOSED = 1,
        VALVE_OPEN =2
    };
    enum struct SystemState
        : long
    {
        OPEN_LOOP = 1,
        CLOSED_LOOP = 2
    };
    struct Data
    {
        double process_variable;
        double upper_threshold;
        double lower_threshold;
        ValveState valve_state;
        SystemState system_state;
        struct ::timespec timestamp;
        std::atomic<long> mutex;
    };
#ifdef PYTHON_BINDING
    struct PyData
    {
        double process_variable;
        double upper_threshold;
        double lower_threshold;
        long valve_state;
        long system_state;
        struct ::timespec timestamp;
        std::atomic<long> mutex;
    };
#endif
    explicit RHC(const std::string& name);
    RHC(const RHC&) = delete;
    RHC& operator=(const RHC&) = delete;
    RHC(RHC&&) = delete;
    RHC& operator=(RHC&&) = delete;
    //~RHC() = default;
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

std::ostream& operator<<(std::ostream& os, const RHC::NoOperation&);
std::ostream& operator<<(std::ostream& os, const RHC::RunStart&);
std::ostream& operator<<(std::ostream& os, const RHC::RunStop&);
std::ostream& operator<<(std::ostream& os, const RHC::UpperThreshold& command);
std::ostream& operator<<(std::ostream& os, const RHC::LowerThreshold& command);
std::ostream& operator<<(std::ostream& os, const RHC::DryAirOn&);
std::ostream& operator<<(std::ostream& os, const RHC::DryAirOff&);
std::ostream& operator<<(std::ostream& os, const RHC::Command& command);
std::ostream& operator<<(std::ostream& os, const RHC::ValveState& state);
std::ostream& operator<<(std::ostream& os, const RHC::SystemState& state);
std::ostream& operator<<(std::ostream& os, const RHC::Data& data);

}       // namespace IPC

}       // namespace SCR

#include "scr_rhc_ipc.icc"

#endif  // !SCR_RHC_IPC_HH_
