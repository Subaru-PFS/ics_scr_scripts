#ifndef ETN_PDU_IPC_HH_
#define ETN_PDU_IPC_HH_

#ifdef PYTHON_BINDING
#  include <array>
#endif
#include <atomic>
#include <iostream>
#include <string>
#include <variant>
#include <cstdint>
#include <ctime>
#include "boost/interprocess/ipc/message_queue.hpp"
#include "boost/interprocess/managed_shared_memory.hpp"

namespace ETN
{

namespace IPC
{

class PDU
{
public:
    struct NoOperation
    {
    };
    struct SetState
    {
        int outlet;
        bool state;

        SetState(int outlet_, bool state_);
    };
    struct TurnOn
    {
        int outlet;

        explicit TurnOn(int outlet_);
    };
    struct TurnOff
    {
        int outlet;

        explicit TurnOff(int outlet_);
    };
    using Command =
        std::variant<
            NoOperation,
            SetState,
            TurnOn,
            TurnOff
        >;
    struct Data
    {
        std::int32_t states[16];
        struct ::timespec timestamp;
        std::atomic<long> mutex;
    };
#ifdef PYTHON_BINDING
    struct PyData
    {
        std::array<std::int32_t, 16> states;
        struct ::timespec timestamp;
        std::atomic<long> mutex;
    };
#endif
    explicit PDU(const std::string& name);
    PDU(const PDU&) = delete;
    PDU& operator=(const PDU&) = delete;
    PDU(PDU&&) = delete;
    PDU& operator=(PDU&&) = delete;
    //~PDU() = default;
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

std::ostream& operator<<(std::ostream& os, const PDU::NoOperation&);
std::ostream& operator<<(std::ostream& os, const PDU::SetState& command);
std::ostream& operator<<(std::ostream& os, const PDU::TurnOn& command);
std::ostream& operator<<(std::ostream& os, const PDU::TurnOff& command);
std::ostream& operator<<(std::ostream& os, const PDU::Command& command);
std::ostream& operator<<(std::ostream& os, const PDU::Data& data);

}       // namespace IPC

}       // namespace ETN

#include "etn_pdu_ipc.icc"

#endif  // !ETN_PDU_IPC_HH_
