#ifndef AA_ACTUATED_VALVE_IPC_HH_
#define AA_ACTUATED_VALVE_IPC_HH_

#ifdef PYTHON_BINDING
#  include <array>
#endif
#include <atomic>
#include <iostream>
#include <string>
#include <variant>
#include <cstdint>
#include <ctime>
#include "boost/interprocess/ipc/message_queue.hpp"
#include "boost/interprocess/managed_shared_memory.hpp"

namespace AA
{

namespace IPC
{

class ActuatedValve
{
public:
    struct NoOperation
    {
    };
    struct SetValveState
    {
        int valve;
        bool state;

        SetValveState(int valve_, bool state_);
    };
    struct SetPowerState
    {
        int valve;
        bool state;

        SetPowerState(int valve_, bool state_);
    };
    struct SetState
    {
        int valve;
        bool valve_state;
        bool power_state;

        SetState(int valve_, bool valve_state_, bool power_state_);
    };
    using Command =
        std::variant<
            NoOperation,
            SetValveState,
            SetPowerState,
            SetState
        >;
    struct Data
    {
        std::int32_t states[8]; // (power << 1) | valve
        struct ::timespec timestamp;
        std::atomic<long> mutex;
    };
#ifdef PYTHON_BINDING
    struct PyData
    {
        std::array<std::int32_t, 8> states;     // (power << 1) | valve
        struct ::timespec timestamp;
        std::atomic<long> mutex;
    };
#endif
    explicit ActuatedValve(const std::string& name);
    ActuatedValve(const ActuatedValve&) = delete;
    ActuatedValve& operator=(const ActuatedValve&) = delete;
    ActuatedValve(ActuatedValve&&) = delete;
    ActuatedValve& operator=(ActuatedValve&&) = delete;
    //~ActuatedValve() = default;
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

std::ostream& operator<<(std::ostream& os, const ActuatedValve::NoOperation&);
std::ostream& operator<<(std::ostream& os, const ActuatedValve::SetValveState& command);
std::ostream& operator<<(std::ostream& os, const ActuatedValve::SetPowerState& command);
std::ostream& operator<<(std::ostream& os, const ActuatedValve::SetState& command);
std::ostream& operator<<(std::ostream& os, const ActuatedValve::Command& command);
std::ostream& operator<<(std::ostream& os, const ActuatedValve::Data& data);

}       // namespace IPC

}       // namespace AA

#include "aa_actuated_valve_ipc.icc"

#endif  // !AA_ACTUATED_VALVE_IPC_HH_
