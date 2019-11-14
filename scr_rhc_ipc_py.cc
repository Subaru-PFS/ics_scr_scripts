#include <string>
#include "pybind11/pybind11.h"
#include "scr_rhc_ipc.hh"

PYBIND11_MODULE(scr_rhc_ipc, m)
{
    pybind11::module::import("std_ctime");
    pybind11::enum_<SCR::RHCStateId>(m, "RHCStateId")
        .value("OPEN_LOOP", SCR::RHCStateId::OPEN_LOOP)
        .value("CLOSED_LOOP", SCR::RHCStateId::CLOSED_LOOP)
        .export_values()
        ;
    pybind11::enum_<SCR::RHCValveStateId>(m, "RHCValveStateId")
        .value("VALVE_CLOSED", SCR::RHCValveStateId::VALVE_CLOSED)
        .value("VALVE_OPEN", SCR::RHCValveStateId::VALVE_OPEN)
        .export_values()
        ;
    pybind11::enum_<SCR::RHCCommandId>(m, "RHCCommandId")
        .value("RUN_START", SCR::RHCCommandId::RUN_START)
        .value("RUN_STOP", SCR::RHCCommandId::RUN_STOP)
        .value("UPPER_THRESHOLD", SCR::RHCCommandId::UPPER_THRESHOLD)
        .value("LOWER_THRESHOLD", SCR::RHCCommandId::LOWER_THRESHOLD)
        .value("DRY_AIR_ON", SCR::RHCCommandId::DRY_AIR_ON)
        .value("DRY_AIR_OFF", SCR::RHCCommandId::DRY_AIR_OFF)
        .export_values()
        ;
    pybind11::class_<SCR::RHCCommand>(m, "RHCCommand")
        .def(pybind11::init<enum SCR::RHCCommandId, double>())
        .def_readwrite("id", &SCR::RHCCommand::id)
        .def_readwrite("data", &SCR::RHCCommand::data)
        ;
    pybind11::class_<SCR::PyRHCData>(m, "RHCData")
        .def(pybind11::init<>())
        .def_readwrite("timestamp", &SCR::PyRHCData::timestamp)
        .def_readwrite("process_variable", &SCR::PyRHCData::process_variable)
        .def_readwrite("upper_threshold", &SCR::PyRHCData::upper_threshold)
        .def_readwrite("lower_threshold", &SCR::PyRHCData::lower_threshold)
        .def_readwrite("valve_state", &SCR::PyRHCData::valve_state)
        .def_readwrite("system_state", &SCR::PyRHCData::system_state)
        ;
    pybind11::class_<SCR::RHCIPC>(m, "RHCIPC")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &SCR::RHCIPC::enqueue_command, pybind11::arg("command"), pybind11::arg("priority") = 0)
        .def("dequeue_command", &SCR::RHCIPC::dequeue_command)
        .def("ref_data", pybind11::overload_cast<>(&SCR::RHCIPC::ref_data), pybind11::return_value_policy::reference)
        .def("cref_data", pybind11::overload_cast<>(&SCR::RHCIPC::ref_data, pybind11::const_), pybind11::return_value_policy::reference)
        ;
}
