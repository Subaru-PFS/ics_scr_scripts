#ifndef MHS_ENU_IPC_HH_
#define MHS_ENU_IPC_HH_

#ifdef PYTHON_BINDING
#  include <array>
#endif
#include <atomic>
#include <iostream>
#include <string>
#include <ctime>
#include "boost/interprocess/managed_shared_memory.hpp"

namespace MHS
{

namespace IPC
{

class ENU
{
public:
    struct Data
    {
        double temps[20];
        struct ::timespec timestamp;
        std::atomic<long> mutex;
    };
#ifdef PYTHON_BINDING
    struct PyData
    {
        std::array<double, 20> temps;
        struct ::timespec timestamp;
        std::atomic<long> mutex;
    };
#endif
    explicit ENU(const std::string& name);
    ENU(const ENU&) = delete;
    ENU& operator=(const ENU&) = delete;
    ENU(ENU&&) = delete;
    ENU& operator=(ENU&&) = delete;
    //~ENU() = default;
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
    boost::interprocess::managed_shared_memory m_;
    Data* p_;
};

std::ostream& operator<<(std::ostream& os, const ENU::Data& data);

}       // namespace IPC

}       // namespace MHS

#include "mhs_enu_ipc.icc"

#endif  // !MHS_ENU_IPC_HH_
