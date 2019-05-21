#include <string>
#include <cstdint>
#include "pybind11/pybind11.h"
#include "etn_pdu_ipc.hh"

PYBIND11_MODULE(etn_pdu_ipc, m)
{
    pybind11::module::import("std_array");
    pybind11::module::import("std_ctime");
    pybind11::enum_<ETN::PDUCommandId>(m, "PDUCommandId")
        .value("SET_STATE", ETN::PDUCommandId::SET_STATE)
        .value("TURN_ON", ETN::PDUCommandId::TURN_ON)
        .value("TURN_OFF", ETN::PDUCommandId::TURN_OFF)
        .export_values()
        ;
    pybind11::class_<ETN::PDUCommand>(m, "PDUCommand")
        .def(pybind11::init<enum ETN::PDUCommandId, std::int32_t, std::int32_t>())
        .def_readwrite("id", &ETN::PDUCommand::id)
        .def_readwrite("data1", &ETN::PDUCommand::data1)
        .def_readwrite("data2", &ETN::PDUCommand::data2)
        ;
    pybind11::class_<ETN::PyPDUData>(m, "PDUData")
        .def(pybind11::init<>())
        .def("json", [](const ETN::PyPDUData& self) {
                pybind11::list l;
                for (const auto& x: self.states)
                    l.append(x);
                using namespace pybind11::literals;
                return pybind11::dict(
                    "timestamp"_a = pybind11::cast(self.timestamp).attr("json")(),
                    "data"_a = l
                    );
            })
        .def_readwrite("timestamp", &ETN::PyPDUData::timestamp)
        .def_readwrite("states", &ETN::PyPDUData::states)
        ;
    pybind11::class_<ETN::PDUIPC>(m, "PDUIPC")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &ETN::PDUIPC::enqueue_command)
        .def("dequeue_command", &ETN::PDUIPC::dequeue_command)
        .def("ref_data", pybind11::overload_cast<>(&ETN::PDUIPC::ref_data), pybind11::return_value_policy::reference)
        .def("cref_data", pybind11::overload_cast<>(&ETN::PDUIPC::ref_data, pybind11::const_), pybind11::return_value_policy::reference)
        ;
}
