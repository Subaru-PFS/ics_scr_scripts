#include <string>
#include "pybind11/pybind11.h"
#include "pybind11_stl.h"
#include "etn_pdu_ipc.hh"

using namespace ETN::IPC;

PYBIND11_MODULE(etn_pdu_ipc, m)
{
    pybind11::module::import("std_array");
    pybind11::module::import("std_ctime");
    auto p = pybind11::class_<PDU>(m, "PDU")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &PDU::enqueue_command, pybind11::arg("command"), pybind11::arg("priority") = 0)
        .def("dequeue_command", &PDU::dequeue_command)
        .def("ref_data", pybind11::overload_cast<>(&PDU::ref_data), pybind11::return_value_policy::reference)
        .def("cref_data", pybind11::overload_cast<>(&PDU::ref_data, pybind11::const_), pybind11::return_value_policy::reference)
        ;
    pybind11::class_<PDU::NoOperation>(p, "NoOperation")
        .def(pybind11::init<>())
        ;
    pybind11::class_<PDU::SetState>(p, "SetState")
        .def(pybind11::init<int, bool>())
        .def_readwrite("outlet", &PDU::SetState::outlet)
        .def_readwrite("state", &PDU::SetState::state)
        ;
    pybind11::class_<PDU::TurnOn>(p, "TurnOn")
        .def(pybind11::init<int>())
        .def_readwrite("outlet", &PDU::TurnOn::outlet)
        ;
    pybind11::class_<PDU::TurnOff>(p, "TurnOff")
        .def(pybind11::init<int>())
        .def_readwrite("outlet", &PDU::TurnOff::outlet)
        ;
    pybind11::class_<PDU::PyData>(p, "Data")
        .def(pybind11::init<>())
        .def_readwrite("states", &PDU::PyData::states)
        .def_readwrite("timestamp", &PDU::PyData::timestamp)
        ;
}
