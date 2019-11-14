#ifndef SCR_RHC_IPC_HH_
#define SCR_RHC_IPC_HH_

#include <iostream>
#include <string>
#include <ctime>
#include "boost/interprocess/ipc/message_queue.hpp"
#include "boost/interprocess/managed_shared_memory.hpp"

namespace SCR
{
#if 0
}
#endif

enum struct RHCStateId
    : long
{
    OPEN_LOOP = 1,
    CLOSED_LOOP = 2
};

std::ostream& operator<<(std::ostream& os, RHCStateId id);

enum struct RHCValveStateId
    : long
{
    VALVE_CLOSED = 1,
    VALVE_OPEN =2
};

std::ostream& operator<<(std::ostream& os, RHCValveStateId id);

enum struct RHCCommandId
    : long
{
    RUN_START = 1,
    RUN_STOP = 2,
    UPPER_THRESHOLD = 3,
    LOWER_THRESHOLD = 4,
    DRY_AIR_ON = 5,
    DRY_AIR_OFF = 6
};

std::ostream& operator<<(std::ostream& os, RHCCommandId id);

struct RHCCommand
{
    RHCCommandId id;
    double data;
};

std::ostream& operator<<(std::ostream& os, const RHCCommand& command);

struct RHCData
{
    struct ::timespec timestamp;
    double process_variable;
    double upper_threshold;
    double lower_threshold;
    RHCValveStateId valve_state;
    RHCStateId system_state;
};

std::ostream& operator<<(std::ostream& os, const RHCData& data);

#ifdef PYTHON_BINDING

struct PyRHCData
{
    struct ::timespec timestamp;
    double process_variable;
    double upper_threshold;
    double lower_threshold;
    long valve_state;
    long system_state;
};

#endif

class RHCIPC
{
public:
    explicit RHCIPC(const std::string& name);
    RHCIPC(const RHCIPC&) = delete;
    RHCIPC& operator=(const RHCIPC&) = delete;
    RHCIPC(RHCIPC&&) = delete;
    RHCIPC& operator=(RHCIPC&&) = delete;
    //~RHCIPC() = default;
    bool enqueue_command(const RHCCommand& command, unsigned int priority = 0);
    bool dequeue_command(RHCCommand& command, unsigned int& priority);
#ifdef PYTHON_BINDING
    PyRHCData* ref_data();
    const PyRHCData* ref_data() const;
#else
    RHCData& ref_data();
    const RHCData& ref_data() const;
#endif
private:
    static constexpr const char* SHARED_MEMORY_NAME = "PFS_IPC";
    static constexpr boost::interprocess::managed_shared_memory::size_type SHARED_MEMORY_SIZE = 1 << 13;    // bytes
    static constexpr boost::interprocess::message_queue::size_type MESSAGE_QUEUE_SIZE = 64; // number of messages
    boost::interprocess::managed_shared_memory m_;
    boost::interprocess::message_queue q_;
    RHCData* p_;
};

}       // namespace SCR

#include "scr_rhc_ipc.icc"

#endif  // !SCR_RHC_IPC_HH_
