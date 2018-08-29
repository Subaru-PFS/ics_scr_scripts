#ifndef MHS_ENU_IPC_HH_
#define MHS_ENU_IPC_HH_

#ifdef PYTHON_BINDING
#  include <array>
#endif
#include <iostream>
#include <string>
#include <cstdint>
#include <ctime>
#include "boost/interprocess/ipc/message_queue.hpp"
#include "boost/interprocess/managed_shared_memory.hpp"

namespace MHS
{
#if 0
}
#endif

enum struct ENUCommandId
    : std::int32_t
{
    NOP = 1
};

std::ostream& operator<<(std::ostream& os, ENUCommandId id);

struct ENUCommand
{
    ENUCommandId id;
    std::int32_t data;
};

std::ostream& operator<<(std::ostream& os, const ENUCommand& command);

struct ENUData
{
    struct ::timespec timestamp;
    double temps[8];
};

std::ostream& operator<<(std::ostream& os, const ENUData& data);

#ifdef PYTHON_BINDING

struct PyENUData
{
    struct ::timespec timestamp;
    std::array<double, 8> temps;
};

#endif

class ENUIPC
{
public:
    explicit ENUIPC(const std::string& name);
    ENUIPC(const ENUIPC&) = delete;
    ENUIPC& operator=(const ENUIPC&) = delete;
    ENUIPC(ENUIPC&&) = delete;
    ENUIPC& operator=(ENUIPC&&) = delete;
    //~ENUIPC() = default;
    bool enqueue_command(const ENUCommand& command, unsigned int priority = 0);
    bool dequeue_command(ENUCommand& command, unsigned int& priority);
#ifdef PYTHON_BINDING
    PyENUData* ref_data();
    const PyENUData* ref_data() const;
    PyENUData copy_data() const;
#else
    ENUData& ref_data();
    const ENUData& ref_data() const;
#endif
private:
    static constexpr const char* SHARED_MEMORY_NAME = "PFS_IPC";
    static constexpr boost::interprocess::managed_shared_memory::size_type SHARED_MEMORY_SIZE = 1 << 13;    // bytes
    static constexpr boost::interprocess::message_queue::size_type MESSAGE_QUEUE_SIZE = 64; // number of messages
    boost::interprocess::managed_shared_memory m_;
    boost::interprocess::message_queue q_;
    ENUData* p_;
};

}       // namespace MHS

#include "mhs_enu_ipc.icc"

#endif  // !MHS_ENU_IPC_HH_
