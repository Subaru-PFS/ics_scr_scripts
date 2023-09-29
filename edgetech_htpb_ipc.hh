#ifndef EDGETECH_HTPB_IPC_HH_
#define EDGETECH_HTPB_IPC_HH_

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

namespace Edgetech
{

namespace IPC
{

class HTPB
{
public:
    struct NoOperation
    {
    };
    struct Acquire
    {
    };
    using Command =
        std::variant<
            NoOperation,
            Acquire
        >;
    struct Data
    {
        double readings[3];
        struct ::timespec timestamp;
        std::atomic<long> mutex;
    };
#ifdef PYTHON_BINDING
    struct PyData
    {
        std::array<double, 3> readings;
        struct ::timespec timestamp;
        std::atomic<long> mutex;
    };
#endif
    explicit HTPB(const std::string& name);
    HTPB(const HTPB&) = delete;
    HTPB& operator=(const HTPB&) = delete;
    HTPB(HTPB&&) = delete;
    HTPB& operator=(HTPB&&) = delete;
    //~HTPB() = default;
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

std::ostream& operator<<(std::ostream& os, const HTPB::NoOperation&);
std::ostream& operator<<(std::ostream& os, const HTPB::Acquire&);
std::ostream& operator<<(std::ostream& os, const HTPB::Command& command);
std::ostream& operator<<(std::ostream& os, const HTPB::Data& data);

}       // namespace IPC

}       // namespace Edgetech

#include "edgetech_htpb_ipc.icc"

#endif  // !EDGETECH_HTPB_IPC_HH_
