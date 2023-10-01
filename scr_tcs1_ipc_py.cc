#include <string>
#include <ctime>
#include "pybind11/pybind11.h"
#include "pybind11_stl.h"
#include "scr_tcs1_ipc.hh"

using namespace SCR::IPC;

PYBIND11_MODULE(scr_tcs1_ipc, m)
{
    pybind11::module::import("std_array");
    pybind11::module::import("std_ctime");
    auto p = pybind11::class_<TCS1>(m, "TCS1")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &TCS1::enqueue_command, pybind11::arg("command"), pybind11::arg("priority") = 0)
        .def("dequeue_command", &TCS1::dequeue_command)
        .def("ref_data", pybind11::overload_cast<>(&TCS1::ref_data), pybind11::return_value_policy::reference)
        .def("cref_data", pybind11::overload_cast<>(&TCS1::ref_data, pybind11::const_), pybind11::return_value_policy::reference)
        ;
    pybind11::class_<TCS1::NoOperation>(p, "NoOperation")
        .def(pybind11::init<>())
        ;
    pybind11::class_<TCS1::SetpointValue>(p, "SetpointValue")
        .def(pybind11::init<double>())
        .def_readwrite("value", &TCS1::SetpointValue::value)
        ;
    pybind11::class_<TCS1::OffsetValue>(p, "OffsetValue")
        .def(pybind11::init<double>())
        .def_readwrite("value", &TCS1::OffsetValue::value)
        ;
    pybind11::class_<TCS1::ProportionalGain>(p, "ProportionalGain")
        .def(pybind11::init<double>())
        .def_readwrite("value", &TCS1::ProportionalGain::value)
        ;
    pybind11::class_<TCS1::IntegralGain>(p, "IntegralGain")
        .def(pybind11::init<double>())
        .def_readwrite("value", &TCS1::IntegralGain::value)
        ;
    pybind11::class_<TCS1::DerivativeGain>(p, "DerivativeGain")
        .def(pybind11::init<double>())
        .def_readwrite("value", &TCS1::DerivativeGain::value)
        ;
    pybind11::class_<TCS1::IntegralLimit>(p, "IntegralLimit")
        .def(pybind11::init<double>())
        .def_readwrite("value", &TCS1::IntegralLimit::value)
        ;
    pybind11::class_<TCS1::ControlLowerLimit>(p, "ControlLowerLimit")
        .def(pybind11::init<double>())
        .def_readwrite("value", &TCS1::ControlLowerLimit::value)
        ;
    pybind11::class_<TCS1::ControlUpperLimit>(p, "ControlUpperLimit")
        .def(pybind11::init<double>())
        .def_readwrite("value", &TCS1::ControlUpperLimit::value)
        ;
    pybind11::class_<TCS1::SamplingInterval>(p, "SamplingInterval")
        .def(pybind11::init<std::time_t>())
        .def_readwrite("value", &TCS1::SamplingInterval::value)
        ;
    pybind11::class_<TCS1::RunStart>(p, "RunStart")
        .def(pybind11::init<>())
        ;
    pybind11::class_<TCS1::RunStop>(p, "RunStop")
        .def(pybind11::init<>())
        ;
    pybind11::class_<TCS1::ProcessValueWeight>(p, "ProcessValueWeight")
        .def(pybind11::init<long, double>())
        .def_readwrite("index", &TCS1::ProcessValueWeight::index)
        .def_readwrite("value", &TCS1::ProcessValueWeight::value)
        ;
    pybind11::enum_<TCS1::SystemState>(p, "SystemState")
        .value("OPEN_LOOP", TCS1::SystemState::OPEN_LOOP)
        .value("CLOSED_LOOP", TCS1::SystemState::CLOSED_LOOP)
        .export_values()
        ;
    pybind11::class_<TCS1::PyData>(p, "Data")
        .def(pybind11::init<>())
        .def_readwrite("process_value", &TCS1::PyData::process_value)
        .def_readwrite("setpoint_value", &TCS1::PyData::setpoint_value)
        .def_readwrite("offset_value", &TCS1::PyData::offset_value)
        .def_readwrite("control_value", &TCS1::PyData::control_value)
        .def_readwrite("proportional_gain", &TCS1::PyData::proportional_gain)
        .def_readwrite("integral_gain", &TCS1::PyData::integral_gain)
        .def_readwrite("derivative_gain", &TCS1::PyData::derivative_gain)
        .def_readwrite("integral_limit", &TCS1::PyData::integral_limit)
        .def_readwrite("control_lower_limit", &TCS1::PyData::control_lower_limit)
        .def_readwrite("control_upper_limit", &TCS1::PyData::control_upper_limit)
        .def_readwrite("sampling_interval", &TCS1::PyData::sampling_interval)
        .def_readwrite("system_state", &TCS1::PyData::system_state)
        .def_readwrite("process_value_weights", &TCS1::PyData::process_value_weights)
        .def_readwrite("timestamp", &TCS1::PyData::timestamp)
        ;
}
