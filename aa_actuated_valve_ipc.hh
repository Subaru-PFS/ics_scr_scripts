#ifndef AA_ACTUATED_VALVE_IPC_HH_
#define AA_ACTUATED_VALVE_IPC_HH_

#ifdef PYTHON_BINDING
#  include <array>
#endif
#include <iostream>
#include <string>
#include <cstdint>
#include <ctime>
#include "boost/interprocess/ipc/message_queue.hpp"
#include "boost/interprocess/managed_shared_memory.hpp"

namespace AA
{
#if 0
}
#endif

enum struct ActuatedValveCommandId
    : std::int32_t
{
    SET_VALVE_STATE = 1,
    SET_POWER_STATE = 2,
    SET_STATE = 3
};

std::ostream& operator<<(std::ostream& os, ActuatedValveCommandId id);

struct ActuatedValveCommand
{
    ActuatedValveCommandId id;
    std::int32_t data1; // valve id
    std::int32_t data2; // valve state
    std::int32_t data3; // power state
};

std::ostream& operator<<(std::ostream& os, const ActuatedValveCommand& command);

struct ActuatedValveData
{
    std::time_t timestamp;
    std::int32_t states[8];     // (power << 1) | valve
};

std::ostream& operator<<(std::ostream& os, const ActuatedValveData& data);

#ifdef PYTHON_BINDING

struct PyActuatedValveData
{
    std::time_t timestamp;
    std::array<std::int32_t, 8> states; // (power << 1) | valve
};

#endif

class ActuatedValveIPC
{
public:
    explicit ActuatedValveIPC(const std::string& name);
    ActuatedValveIPC(const ActuatedValveIPC&) = delete;
    ActuatedValveIPC& operator=(const ActuatedValveIPC&) = delete;
    ActuatedValveIPC(ActuatedValveIPC&&) = delete;
    ActuatedValveIPC& operator=(ActuatedValveIPC&&) = delete;
    //~ActuatedValveIPC() = default;
    bool enqueue_command(const ActuatedValveCommand& command, unsigned int priority = 0);
    bool dequeue_command(ActuatedValveCommand& command, unsigned int& priority);
#ifdef PYTHON_BINDING
    PyActuatedValveData* ref_data();
    const PyActuatedValveData* ref_data() const;
    PyActuatedValveData copy_data() const;
#else
    ActuatedValveData& ref_data();
    const ActuatedValveData& ref_data() const;
#endif
private:
    static constexpr const char* SHARED_MEMORY_NAME = "PFS_IPC";
    static constexpr boost::interprocess::managed_shared_memory::size_type SHARED_MEMORY_SIZE = 1 << 13;    // bytes
    static constexpr boost::interprocess::message_queue::size_type MESSAGE_QUEUE_SIZE = 64; // number of messages
    boost::interprocess::managed_shared_memory m_;
    boost::interprocess::message_queue q_;
    ActuatedValveData* p_;
};

}       // namespace AA

#include "aa_actuated_valve_ipc.icc"

#endif  // !AA_ACTUATED_VALVE_IPC_HH_
