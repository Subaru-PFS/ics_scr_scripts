#include "boost/interprocess/ipc/message_queue.hpp"
#include "boost/interprocess/managed_shared_memory.hpp"

int
main()
{
    boost::interprocess::shared_memory_object::remove("PFS_IPC");
    boost::interprocess::message_queue::remove("keysight1");
    boost::interprocess::message_queue::remove("keysight2");
    boost::interprocess::message_queue::remove("sim_keysight1");
    boost::interprocess::message_queue::remove("sim_keysight2");
    boost::interprocess::message_queue::remove("eaton1");
    boost::interprocess::message_queue::remove("eaton2");
    boost::interprocess::message_queue::remove("sim_eaton1");
    boost::interprocess::message_queue::remove("sim_eaton2");
    boost::interprocess::message_queue::remove("smc1");
    boost::interprocess::message_queue::remove("smc2");
    boost::interprocess::message_queue::remove("sim_smc1");
    boost::interprocess::message_queue::remove("sim_smc2");
    boost::interprocess::message_queue::remove("ccs");
    return 0;
}
