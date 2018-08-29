#ifndef SMC_HRZ_IPC_HH_
#define SMC_HRZ_IPC_HH_

#ifdef PYTHON_BINDING
#  include <array>
#endif
#include <iostream>
#include <string>
#include <cstdint>
#include <ctime>
#include "boost/interprocess/ipc/message_queue.hpp"
#include "boost/interprocess/managed_shared_memory.hpp"

namespace SMC
{
#if 0
}
#endif

enum struct HRZCommandId
    : std::int32_t
{
    SET_TEMPERATURE = 1,
    SET_FLOW_RATE = 2,
    RUN_START = 3,
    RUN_STOP = 4
};

std::ostream& operator<<(std::ostream& os, HRZCommandId id);

struct HRZCommand
{
    HRZCommandId id;
    std::int32_t data;
};

std::ostream& operator<<(std::ostream& os, const HRZCommand& command);

struct HRZData
{
    std::time_t timestamp;
    std::uint16_t registers[16];
};

std::ostream& operator<<(std::ostream& os, const HRZData& data);

#ifdef PYTHON_BINDING

struct PyHRZData
{
    std::time_t timestamp;
    std::array<std::int16_t, 16> registers;
};

#endif

class HRZIPC
{
public:
    explicit HRZIPC(const std::string& name);
    HRZIPC(const HRZIPC&) = delete;
    HRZIPC& operator=(const HRZIPC&) = delete;
    HRZIPC(HRZIPC&&) = delete;
    HRZIPC& operator=(HRZIPC&&) = delete;
    //~HRZIPC() = default;
    bool enqueue_command(const HRZCommand& command, unsigned int priority = 0);
    bool dequeue_command(HRZCommand& command, unsigned int& priority);
#ifdef PYTHON_BINDING
    PyHRZData* ref_data();
    const PyHRZData* ref_data() const;
    PyHRZData copy_data() const;
#else
    HRZData& ref_data();
    const HRZData& ref_data() const;
#endif
private:
    static constexpr const char* SHARED_MEMORY_NAME = "PFS_IPC";
    static constexpr boost::interprocess::managed_shared_memory::size_type SHARED_MEMORY_SIZE = 1 << 13;    // bytes
    static constexpr boost::interprocess::message_queue::size_type MESSAGE_QUEUE_SIZE = 64; // number of messages
    boost::interprocess::managed_shared_memory m_;
    boost::interprocess::message_queue q_;
    HRZData* p_;
};

}       // namespace SMC

#include "smc_hrz_ipc.icc"

#endif  // !SMC_HRZ_IPC_HH_
