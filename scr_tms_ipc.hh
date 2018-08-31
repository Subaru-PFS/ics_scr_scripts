#ifndef SCR_TMS_IPC_HH_
#define SCR_TMS_IPC_HH_

#ifdef PYTHON_BINDING
#  include <array>
#endif
#include <iostream>
#include <string>
#include <cstdint>
#include <ctime>
#include "boost/interprocess/ipc/message_queue.hpp"
#include "boost/interprocess/managed_shared_memory.hpp"

namespace SCR
{
#if 0
}
#endif

enum struct TMSCommandId
    : std::int32_t
{
    SET_WEIGHT = 1,
};

std::ostream& operator<<(std::ostream& os, TMSCommandId id);

struct TMSCommand
{
    TMSCommandId id;
    std::int32_t idata;
    double data;
};

std::ostream& operator<<(std::ostream& os, const TMSCommand& command);

struct TMSData
{
    struct ::timespec timestamp;
    double process_temperature;
    double temperature_weights[20];
};

std::ostream& operator<<(std::ostream& os, const TMSData& data);

#ifdef PYTHON_BINDING


struct PyTMSData
{
    struct ::timespec timestamp;
    double process_temperature;
    std::array<double, 20> temperature_weights;
};

#endif

class TMSIPC
{
public:
    explicit TMSIPC(const std::string& name);
    TMSIPC(const TMSIPC&) = delete;
    TMSIPC& operator=(const TMSIPC&) = delete;
    TMSIPC(TMSIPC&&) = delete;
    TMSIPC& operator=(TMSIPC&&) = delete;
    //~TMSIPC() = default;
    bool enqueue_command(const TMSCommand& command, unsigned int priority = 0);
    bool dequeue_command(TMSCommand& command, unsigned int& priority);
#ifdef PYTHON_BINDING
    PyTMSData* ref_data();
    const PyTMSData* ref_data() const;
    PyTMSData copy_data() const;
#else
    TMSData& ref_data();
    const TMSData& ref_data() const;
#endif
private:
    static constexpr const char* SHARED_MEMORY_NAME = "PFS_IPC";
    static constexpr boost::interprocess::managed_shared_memory::size_type SHARED_MEMORY_SIZE = 1 << 13;    // bytes
    static constexpr boost::interprocess::message_queue::size_type MESSAGE_QUEUE_SIZE = 64; // number of messages
    boost::interprocess::managed_shared_memory m_;
    boost::interprocess::message_queue q_;
    TMSData* p_;
};

}       // namespace SCR

#include "scr_tms_ipc.icc"

#endif  // !SCR_TMS_IPC_HH_
