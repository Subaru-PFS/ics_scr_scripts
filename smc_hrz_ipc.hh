#ifndef SMC_HRZ_IPC_HH_
#define SMC_HRZ_IPC_HH_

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

namespace SMC
{

namespace IPC
{

class HRZ
{
public:
    struct NoOperation
    {
    };
    struct SetTemperature
    {
        std::uint16_t data;

        explicit SetTemperature(std::uint16_t data_ = 0);
    };
    struct SetFlowRate
    {
        std::uint16_t data;

        explicit SetFlowRate(std::uint16_t data_ = 0);
    };
    struct RunStart
    {
    };
    struct RunStop
    {
    };
    using Command =
        std::variant<
            NoOperation,
            SetTemperature,
            SetFlowRate,
            RunStart,
            RunStop
        >;
    struct Data
    {
        std::uint16_t registers[16];
        struct ::timespec timestamp;
        std::atomic<long> mutex;
    };
#ifdef PYTHON_BINDING
    struct PyData
    {
        std::array<std::int16_t, 16> registers;
        struct ::timespec timestamp;
        std::atomic<long> mutex;
    };
#endif
    explicit HRZ(const std::string& name);
    HRZ(const HRZ&) = delete;
    HRZ& operator=(const HRZ&) = delete;
    HRZ(HRZ&&) = delete;
    HRZ& operator=(HRZ&&) = delete;
    //~HRZ() = default;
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

std::ostream& operator<<(std::ostream& os, const HRZ::NoOperation&);
std::ostream& operator<<(std::ostream& os, const HRZ::SetTemperature& command);
std::ostream& operator<<(std::ostream& os, const HRZ::SetFlowRate& command);
std::ostream& operator<<(std::ostream& os, const HRZ::RunStart&);
std::ostream& operator<<(std::ostream& os, const HRZ::RunStop&);
std::ostream& operator<<(std::ostream& os, const HRZ::Command& command);
std::ostream& operator<<(std::ostream& os, const HRZ::Data& data);

}       // namespace IPC

}       // namespace SMC

#include "smc_hrz_ipc.icc"

#endif  // !SMC_HRZ_IPC_HH_
