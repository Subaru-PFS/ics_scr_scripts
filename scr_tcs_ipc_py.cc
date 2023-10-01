#include <string>
#include <ctime>
#include "pybind11/pybind11.h"
#include "pybind11_stl.h"
#include "scr_tcs_ipc.hh"

using namespace SCR::IPC;

PYBIND11_MODULE(scr_tcs_ipc, m)
{
    pybind11::module::import("std_array");
    pybind11::module::import("std_ctime");
    auto p = pybind11::class_<TCS>(m, "TCS")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &TCS::enqueue_command, pybind11::arg("command"), pybind11::arg("priority") = 0)
        .def("dequeue_command", &TCS::dequeue_command)
        .def("ref_data", pybind11::overload_cast<>(&TCS::ref_data), pybind11::return_value_policy::reference)
        .def("cref_data", pybind11::overload_cast<>(&TCS::ref_data, pybind11::const_), pybind11::return_value_policy::reference)
        ;
    pybind11::class_<TCS::NoOperation>(p, "NoOperation")
        .def(pybind11::init<>())
        ;
    pybind11::class_<TCS::SetpointValue>(p, "SetpointValue")
        .def(pybind11::init<double>())
        .def_readwrite("value", &TCS::SetpointValue::value)
        ;
    pybind11::class_<TCS::OffsetValue>(p, "OffsetValue")
        .def(pybind11::init<double>())
        .def_readwrite("value", &TCS::OffsetValue::value)
        ;
    pybind11::class_<TCS::ProportionalGain>(p, "ProportionalGain")
        .def(pybind11::init<double>())
        .def_readwrite("value", &TCS::ProportionalGain::value)
        ;
    pybind11::class_<TCS::IntegralGain>(p, "IntegralGain")
        .def(pybind11::init<double>())
        .def_readwrite("value", &TCS::IntegralGain::value)
        ;
    pybind11::class_<TCS::DerivativeGain>(p, "DerivativeGain")
        .def(pybind11::init<double>())
        .def_readwrite("value", &TCS::DerivativeGain::value)
        ;
    pybind11::class_<TCS::IntegralLimit>(p, "IntegralLimit")
        .def(pybind11::init<double>())
        .def_readwrite("value", &TCS::IntegralLimit::value)
        ;
    pybind11::class_<TCS::ControlLowerLimit>(p, "ControlLowerLimit")
        .def(pybind11::init<double>())
        .def_readwrite("value", &TCS::ControlLowerLimit::value)
        ;
    pybind11::class_<TCS::ControlUpperLimit>(p, "ControlUpperLimit")
        .def(pybind11::init<double>())
        .def_readwrite("value", &TCS::ControlUpperLimit::value)
        ;
    pybind11::class_<TCS::ErrorDeadband>(p, "ErrorDeadband")
        .def(pybind11::init<double>())
        .def_readwrite("value", &TCS::ErrorDeadband::value)
        ;
    pybind11::class_<TCS::SamplingInterval>(p, "SamplingInterval")
        .def(pybind11::init<std::time_t>())
        .def_readwrite("value", &TCS::SamplingInterval::value)
        ;
    pybind11::class_<TCS::RunStart>(p, "RunStart")
        .def(pybind11::init<>())
        ;
    pybind11::class_<TCS::RunStop>(p, "RunStop")
        .def(pybind11::init<>())
        ;
    pybind11::class_<TCS::ProcessValueWeight>(p, "ProcessValueWeight")
        .def(pybind11::init<long, double>())
        .def_readwrite("index", &TCS::ProcessValueWeight::index)
        .def_readwrite("value", &TCS::ProcessValueWeight::value)
        ;
    pybind11::class_<TCS::ErrorTransitionBand>(p, "ErrorTransitionBand")
        .def(pybind11::init<double>())
        .def_readwrite("value", &TCS::ErrorTransitionBand::value)
        ;
    pybind11::enum_<TCS::SystemState>(p, "SystemState")
        .value("OPEN_LOOP", TCS::SystemState::OPEN_LOOP)
        .value("CLOSED_LOOP", TCS::SystemState::CLOSED_LOOP)
        .export_values()
        ;
    pybind11::class_<TCS::PyData>(p, "Data")
        .def(pybind11::init<>())
        .def_readwrite("process_value", &TCS::PyData::process_value)
        .def_readwrite("setpoint_value", &TCS::PyData::setpoint_value)
        .def_readwrite("offset_value", &TCS::PyData::offset_value)
        .def_readwrite("control_value", &TCS::PyData::control_value)
        .def_readwrite("proportional_gain", &TCS::PyData::proportional_gain)
        .def_readwrite("integral_gain", &TCS::PyData::integral_gain)
        .def_readwrite("derivative_gain", &TCS::PyData::derivative_gain)
        .def_readwrite("integral_limit", &TCS::PyData::integral_limit)
        .def_readwrite("control_lower_limit", &TCS::PyData::control_lower_limit)
        .def_readwrite("control_upper_limit", &TCS::PyData::control_upper_limit)
        .def_readwrite("error_deadband", &TCS::PyData::error_deadband)
        .def_readwrite("error_transition_band", &TCS::PyData::error_transition_band)
        .def_readwrite("sampling_interval", &TCS::PyData::sampling_interval)
        .def_readwrite("system_state", &TCS::PyData::system_state)
        .def_readwrite("process_value_weights", &TCS::PyData::process_value_weights)
        .def_readwrite("timestamp", &TCS::PyData::timestamp)
        ;
}
