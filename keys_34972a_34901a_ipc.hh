#ifndef KEYS_34972A_34901A_IPC_HH_
#define KEYS_34972A_34901A_IPC_HH_

#ifdef PYTHON_BINDING
#  include <array>
#endif
#include <iostream>
#include <string>
#include <cstdint>
#include <ctime>
#include "boost/interprocess/ipc/message_queue.hpp"
#include "boost/interprocess/managed_shared_memory.hpp"

namespace KEYS
{
#if 0
}
#endif

enum struct DAQCommandId
    : std::int32_t
{
    TRIGGER = 1
};

std::ostream& operator<<(std::ostream& os, DAQCommandId id);

struct DAQCommand
{
    DAQCommandId id;
    std::int32_t data;
};

std::ostream& operator<<(std::ostream& os, const DAQCommand& command);

struct DAQData
{
    std::time_t timestamp;
    double readings[60];
};

std::ostream& operator<<(std::ostream& os, const DAQData& data);

#ifdef PYTHON_BINDING

struct PyDAQData
{
    std::time_t timestamp;
    std::array<double, 60> readings;
};

#endif

class DAQIPC
{
public:
    explicit DAQIPC(const std::string& name);
    DAQIPC(const DAQIPC&) = delete;
    DAQIPC& operator=(const DAQIPC&) = delete;
    DAQIPC(DAQIPC&&) = delete;
    DAQIPC& operator=(DAQIPC&&) = delete;
    //~DAQIPC() = default;
    bool enqueue_command(const DAQCommand& command, unsigned int priority = 0);
    bool dequeue_command(DAQCommand& command, unsigned int& priority);
#ifdef PYTHON_BINDING
    PyDAQData* ref_data();
    const PyDAQData* ref_data() const;
    PyDAQData copy_data() const;
#else
    DAQData& ref_data();
    const DAQData& ref_data() const;
#endif
private:
    static constexpr const char* SHARED_MEMORY_NAME = "PFS_IPC";
    static constexpr boost::interprocess::managed_shared_memory::size_type SHARED_MEMORY_SIZE = 1 << 13;    // bytes
    static constexpr boost::interprocess::message_queue::size_type MESSAGE_QUEUE_SIZE = 64; // number of messages
    boost::interprocess::managed_shared_memory m_;
    boost::interprocess::message_queue q_;
    DAQData* p_;
};

}       // namespace KEYS

#include "keys_34972a_34901a_ipc.icc"

#endif  // !KEYS_34972A_34901A_IPC_HH_
