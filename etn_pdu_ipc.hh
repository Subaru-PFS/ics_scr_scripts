#ifndef ETN_PDU_IPC_HH_
#define ETN_PDU_IPC_HH_

#ifdef PYTHON_BINDING
#  include <array>
#endif
#include <iostream>
#include <string>
#include <cstdint>
#include <ctime>
#include "boost/interprocess/ipc/message_queue.hpp"
#include "boost/interprocess/managed_shared_memory.hpp"

namespace ETN
{
#if 0
}
#endif

enum struct PDUCommandId
    : std::int32_t
{
    SET_STATE = 1,
    TURN_ON = 2,
    TURN_OFF = 3
};

std::ostream& operator<<(std::ostream& os, PDUCommandId id);

struct PDUCommand
{
    PDUCommandId id;
    std::int32_t data1;
    std::int32_t data2;
};

std::ostream& operator<<(std::ostream& os, const PDUCommand& command);

struct PDUData
{
    std::time_t timestamp;
    std::int32_t states[16];
};

std::ostream& operator<<(std::ostream& os, const PDUData& data);

#ifdef PYTHON_BINDING

struct PyPDUData
{
    std::time_t timestamp;
    std::array<std::int32_t, 16> states;
};

#endif

class PDUIPC
{
public:
    explicit PDUIPC(const std::string& name);
    PDUIPC(const PDUIPC&) = delete;
    PDUIPC& operator=(const PDUIPC&) = delete;
    PDUIPC(PDUIPC&&) = delete;
    PDUIPC& operator=(PDUIPC&&) = delete;
    //~PDUIPC() = default;
    bool enqueue_command(const PDUCommand& command, unsigned int priority = 0);
    bool dequeue_command(PDUCommand& command, unsigned int& priority);
#ifdef PYTHON_BINDING
    PyPDUData* ref_data();
    const PyPDUData* ref_data() const;
    PyPDUData copy_data() const;
#else
    PDUData& ref_data();
    const PDUData& ref_data() const;
#endif
private:
    static constexpr const char* SHARED_MEMORY_NAME = "PFS_IPC";
    static constexpr boost::interprocess::managed_shared_memory::size_type SHARED_MEMORY_SIZE = 1 << 13;    // bytes
    static constexpr boost::interprocess::message_queue::size_type MESSAGE_QUEUE_SIZE = 64; // number of messages
    boost::interprocess::managed_shared_memory m_;
    boost::interprocess::message_queue q_;
    PDUData* p_;
};

}       // namespace ETN

#include "etn_pdu_ipc.icc"

#endif  // !ETN_PDU_IPC_HH_
