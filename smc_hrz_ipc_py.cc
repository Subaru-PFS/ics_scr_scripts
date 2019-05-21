#include <string>
#include <cstdint>
#include "pybind11/pybind11.h"
#include "smc_hrz_ipc.hh"

PYBIND11_MODULE(smc_hrz_ipc, m)
{
    pybind11::module::import("std_array");
    pybind11::module::import("std_ctime");
    pybind11::enum_<SMC::HRZCommandId>(m, "HRZCommandId")
        .value("SET_TEMPERATURE", SMC::HRZCommandId::SET_TEMPERATURE)
        .value("SET_FLOW_RATE", SMC::HRZCommandId::SET_FLOW_RATE)
        .value("RUN_START", SMC::HRZCommandId::RUN_START)
        .value("RUN_STOP", SMC::HRZCommandId::RUN_STOP)
        .export_values()
        ;
    pybind11::class_<SMC::HRZCommand>(m, "HRZCommand")
        .def(pybind11::init<enum SMC::HRZCommandId, std::int32_t>())
        .def_readwrite("id", &SMC::HRZCommand::id)
        .def_readwrite("data", &SMC::HRZCommand::data)
        ;
    pybind11::class_<SMC::PyHRZData>(m, "HRZData")
        .def(pybind11::init<>())
        .def("json", [](const SMC::PyHRZData& self) {
                pybind11::list l;
                for (const auto& x: self.registers)
                    l.append(x);
                using namespace pybind11::literals;
                return pybind11::dict(
                    "timestamp"_a = pybind11::cast(self.timestamp).attr("json")(),
                    "data"_a = l
                    );
            })
        .def_readwrite("timestamp", &SMC::PyHRZData::timestamp)
        .def_readwrite("registers", &SMC::PyHRZData::registers)
        ;
    pybind11::class_<SMC::HRZIPC>(m, "HRZIPC")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &SMC::HRZIPC::enqueue_command)
        .def("dequeue_command", &SMC::HRZIPC::dequeue_command)
        .def("ref_data", pybind11::overload_cast<>(&SMC::HRZIPC::ref_data), pybind11::return_value_policy::reference)
        .def("cref_data", pybind11::overload_cast<>(&SMC::HRZIPC::ref_data, pybind11::const_), pybind11::return_value_policy::reference)
        ;
}
