#include <iostream>
#include "boost/interprocess/managed_shared_memory.hpp"
#include "command_line.hh"

int
main(int argc, char** argv)
{
    const CommandLine cl(argc, argv);
    static constexpr const char* SHARED_MEMORY_NAME = "PFS_IPC";
    static constexpr boost::interprocess::managed_shared_memory::size_type SHARED_MEMORY_SIZE = 1 << 13;    // bytes
    boost::interprocess::managed_shared_memory m(boost::interprocess::open_or_create, SHARED_MEMORY_NAME, SHARED_MEMORY_SIZE);
    if (cl.find("--size") != -1)
        std::cerr << "size = " << m.get_size() << std::endl;
    if (cl.find("--free") != -1)
        std::cerr << "free = " << m.get_free_memory() << std::endl;
    if (cl.find("--zero") != -1)
        m.zero_free_memory();
    if (cl.find("--deallocated") != -1)
        std::cerr << "deallocated = " << m.all_memory_deallocated() << std::endl;
    if (cl.find("--check") != -1)
        std::cerr << "check = " << m.check_sanity() << std::endl;
    if (cl.find("--named") != -1)
        std::cerr << "named = " << m.get_num_named_objects() << std::endl;
    if (cl.find("--unique") != -1)
        std::cerr << "unique = " << m.get_num_unique_objects() << std::endl;
    return 0;
}
