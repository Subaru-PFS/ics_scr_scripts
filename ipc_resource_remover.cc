#include "boost/interprocess/ipc/message_queue.hpp"
#include "boost/interprocess/managed_shared_memory.hpp"

int
main()
{
    boost::interprocess::shared_memory_object::remove("PFS_IPC");
    boost::interprocess::message_queue::remove("keys1");
    boost::interprocess::message_queue::remove("keys2");
    boost::interprocess::message_queue::remove("keys3");
    boost::interprocess::message_queue::remove("sim_keys1");
    boost::interprocess::message_queue::remove("sim_keys2");
    boost::interprocess::message_queue::remove("sim_keys3");
    boost::interprocess::message_queue::remove("etn1");
    boost::interprocess::message_queue::remove("etn2");
    boost::interprocess::message_queue::remove("etn3");
    boost::interprocess::message_queue::remove("sim_etn1");
    boost::interprocess::message_queue::remove("sim_etn2");
    boost::interprocess::message_queue::remove("sim_etn3");
    boost::interprocess::message_queue::remove("smc1");
    boost::interprocess::message_queue::remove("smc2");
    boost::interprocess::message_queue::remove("sim_smc1");
    boost::interprocess::message_queue::remove("sim_smc2");
    boost::interprocess::message_queue::remove("tcs1");
    boost::interprocess::message_queue::remove("tcs");
    boost::interprocess::message_queue::remove("enu1");
    boost::interprocess::message_queue::remove("enu2");
    boost::interprocess::message_queue::remove("enu3");
    boost::interprocess::message_queue::remove("enu4");
    boost::interprocess::message_queue::remove("htpb1");
    boost::interprocess::message_queue::remove("sim_htpb1");
    boost::interprocess::message_queue::remove("rhc");
    return 0;
}
