#ifndef EATON_EPDU_IPC_HH_
#define EATON_EPDU_IPC_HH_

#ifdef PYTHON_BINDING
#  include <array>
#endif
#include <iostream>
#include <string>
#include <cstdint>
#include <ctime>
#include "boost/interprocess/ipc/message_queue.hpp"
#include "boost/interprocess/managed_shared_memory.hpp"

namespace Eaton
{
#if 0
}
#endif

enum struct EPDUCommandId
    : std::int32_t
{
    SET_STATE = 1,
    TURN_ON = 2,
    TURN_OFF = 3
};

std::ostream& operator<<(std::ostream& os, EPDUCommandId id);

struct EPDUCommand
{
    EPDUCommandId id;
    std::int32_t data1;
    std::int32_t data2;
};

struct EPDUData
{
    std::time_t timestamp;
    std::int32_t states[16];
};

#ifdef PYTHON_BINDING

struct PyEPDUData
{
    std::time_t timestamp;
    std::array<std::int32_t, 16> states;
};

#endif

class EPDUIPC
{
public:
    explicit EPDUIPC(const std::string& name);
    EPDUIPC(const EPDUIPC&) = delete;
    EPDUIPC& operator=(const EPDUIPC&) = delete;
    EPDUIPC(EPDUIPC&&) = delete;
    EPDUIPC& operator=(EPDUIPC&&) = delete;
    //~EPDUIPC() = default;
    bool enqueue_command(const EPDUCommand& command, unsigned int priority = 0);
    bool dequeue_command(EPDUCommand& command, unsigned int& priority);
#ifdef PYTHON_BINDING
    PyEPDUData copy_data() const;
#else
    EPDUData& ref_data();
    const EPDUData& ref_data() const;
#endif
private:
    static constexpr const char* SHARED_MEMORY_NAME = "PFS_IPC";
    static constexpr boost::interprocess::managed_shared_memory::size_type SHARED_MEMORY_SIZE = 1 << 12;    // bytes
    static constexpr boost::interprocess::message_queue::size_type MESSAGE_QUEUE_SIZE = 64; // number of messages
    boost::interprocess::managed_shared_memory m_;
    boost::interprocess::message_queue q_;
    EPDUData* p_;
};

}       // namespace Eaton

#include "eaton_epdu_ipc.icc"

#endif  // !EATON_EPDU_IPC_HH_
