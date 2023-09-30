#include <string>
#include "pybind11/pybind11.h"
#include "pybind11_stl.h"
#include "scr_rhc_ipc.hh"

using namespace SCR::IPC;

PYBIND11_MODULE(scr_rhc_ipc, m)
{
    pybind11::module::import("std_ctime");
    auto p = pybind11::class_<RHC>(m, "RHC")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &RHC::enqueue_command, pybind11::arg("command"), pybind11::arg("priority") = 0)
        .def("dequeue_command", &RHC::dequeue_command)
        .def("ref_data", pybind11::overload_cast<>(&RHC::ref_data), pybind11::return_value_policy::reference)
        .def("cref_data", pybind11::overload_cast<>(&RHC::ref_data, pybind11::const_), pybind11::return_value_policy::reference)
        ;
    pybind11::class_<RHC::NoOperation>(p, "NoOperation")
        .def(pybind11::init<>())
        ;
    pybind11::class_<RHC::RunStart>(p, "RunStart")
        .def(pybind11::init<>())
        ;
    pybind11::class_<RHC::RunStop>(p, "RunStop")
        .def(pybind11::init<>())
        ;
    pybind11::class_<RHC::UpperThreshold>(p, "UpperThreshold")
        .def(pybind11::init<double>())
        .def_readwrite("threshold", &RHC::UpperThreshold::threshold)
        ;
    pybind11::class_<RHC::LowerThreshold>(p, "LowerThreshold")
        .def(pybind11::init<double>())
        .def_readwrite("threshold", &RHC::LowerThreshold::threshold)
        ;
    pybind11::class_<RHC::DryAirOn>(p, "DryAirOn")
        .def(pybind11::init<>())
        ;
    pybind11::class_<RHC::DryAirOff>(p, "DryAirOff")
        .def(pybind11::init<>())
        ;
    pybind11::enum_<RHC::ValveState>(p, "ValveState")
        .value("VALVE_CLOSED", RHC::ValveState::VALVE_CLOSED)
        .value("VALVE_OPEN", RHC::ValveState::VALVE_OPEN)
        .export_values()
        ;
    pybind11::enum_<RHC::SystemState>(p, "SystemState")
        .value("OPEN_LOOP", RHC::SystemState::OPEN_LOOP)
        .value("CLOSED_LOOP", RHC::SystemState::CLOSED_LOOP)
        .export_values()
        ;
    pybind11::class_<RHC::PyData>(p, "Data")
        .def(pybind11::init<>())
        .def_readwrite("process_variable", &RHC::PyData::process_variable)
        .def_readwrite("upper_threshold", &RHC::PyData::upper_threshold)
        .def_readwrite("lower_threshold", &RHC::PyData::lower_threshold)
        .def_readwrite("valve_state", &RHC::PyData::valve_state)
        .def_readwrite("system_state", &RHC::PyData::system_state)
        .def_readwrite("timestamp", &RHC::PyData::timestamp)
        ;
}
