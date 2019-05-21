#ifndef EDGETECH_HTPB_IPC_HH_
#define EDGETECH_HTPB_IPC_HH_

#ifdef PYTHON_BINDING
#  include <array>
#endif
#include <iostream>
#include <string>
#include <cstdint>
#include <ctime>
#include "boost/interprocess/ipc/message_queue.hpp"
#include "boost/interprocess/managed_shared_memory.hpp"

namespace Edgetech
{
#if 0
}
#endif

enum struct HTPBCommandId
    : std::int32_t
{
    MEASURE = 1
};

std::ostream& operator<<(std::ostream& os, HTPBCommandId id);

struct HTPBCommand
{
    HTPBCommandId id;
    std::int32_t data;
};

std::ostream& operator<<(std::ostream& os, const HTPBCommand& command);

struct HTPBData
{
    struct ::timespec timestamp;
    double readings[3];
};

std::ostream& operator<<(std::ostream& os, const HTPBData& data);

#ifdef PYTHON_BINDING

struct PyHTPBData
{
    struct ::timespec timestamp;
    std::array<double, 3> readings;
};

#endif

class HTPBIPC
{
public:
    explicit HTPBIPC(const std::string& name);
    HTPBIPC(const HTPBIPC&) = delete;
    HTPBIPC& operator=(const HTPBIPC&) = delete;
    HTPBIPC(HTPBIPC&&) = delete;
    HTPBIPC& operator=(HTPBIPC&&) = delete;
    //~HTPBIPC() = default;
    bool enqueue_command(const HTPBCommand& command, unsigned int priority = 0);
    bool dequeue_command(HTPBCommand& command, unsigned int& priority);
#ifdef PYTHON_BINDING
    PyHTPBData* ref_data();
    const PyHTPBData* ref_data() const;
#else
    HTPBData& ref_data();
    const HTPBData& ref_data() const;
#endif
private:
    static constexpr const char* SHARED_MEMORY_NAME = "PFS_IPC";
    static constexpr boost::interprocess::managed_shared_memory::size_type SHARED_MEMORY_SIZE = 1 << 13;    // bytes
    static constexpr boost::interprocess::message_queue::size_type MESSAGE_QUEUE_SIZE = 64; // number of messages
    boost::interprocess::managed_shared_memory m_;
    boost::interprocess::message_queue q_;
    HTPBData* p_;
};

}       // namespace Edgetech

#include "edgetech_htpb_ipc.icc"

#endif  // !EDGETECH_HTPB_IPC_HH_
