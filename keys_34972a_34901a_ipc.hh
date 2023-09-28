#ifndef KEYS_34972A_34901A_IPC_HH_
#define KEYS_34972A_34901A_IPC_HH_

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

namespace KEYS
{

namespace IPC
{

class DAQ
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
        double readings[60];
        struct ::timespec timestamp;
        std::atomic<long> mutex;
    };
#ifdef PYTHON_BINDING
    struct PyData
    {
        std::array<double, 60> readings;
        struct ::timespec timestamp;
        std::atomic<long> mutex;
    };
#endif
    explicit DAQ(const std::string& name);
    DAQ(const DAQ&) = delete;
    DAQ& operator=(const DAQ&) = delete;
    DAQ(DAQ&&) = delete;
    DAQ& operator=(DAQ&&) = delete;
    //~DAQ() = default;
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

std::ostream& operator<<(std::ostream& os, const DAQ::NoOperation&);
std::ostream& operator<<(std::ostream& os, const DAQ::Acquire&);
std::ostream& operator<<(std::ostream& os, const DAQ::Command& command);
std::ostream& operator<<(std::ostream& os, const DAQ::Data& data);

}       // namespace IPC

}       // namespace KEYS

#include "keys_34972a_34901a_ipc.icc"

#endif  // !KEYS_34972A_34901A_IPC_HH_
