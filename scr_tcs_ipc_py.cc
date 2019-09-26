#include <string>
#include <cstdint>
#include "pybind11/pybind11.h"
#include "scr_tcs_ipc.hh"

PYBIND11_MODULE(scr_tcs_ipc, m)
{
    pybind11::module::import("std_array");
    pybind11::module::import("std_ctime");
    pybind11::enum_<SCR::TCSStateId>(m, "TCSStateId")
        .value("OPEN_LOOP", SCR::TCSStateId::OPEN_LOOP)
        .value("CLOSED_LOOP", SCR::TCSStateId::CLOSED_LOOP)
        .export_values()
        ;
    pybind11::enum_<SCR::TCSCommandId>(m, "TCSCommandId")
        .value("SETPOINT_VALUE", SCR::TCSCommandId::SETPOINT_VALUE)
        .value("OFFSET_VALUE", SCR::TCSCommandId::OFFSET_VALUE)
        .value("PROPORTIONAL_GAIN", SCR::TCSCommandId::PROPORTIONAL_GAIN)
        .value("INTEGRAL_GAIN", SCR::TCSCommandId::INTEGRAL_GAIN)
        .value("DERIVATIVE_GAIN", SCR::TCSCommandId::DERIVATIVE_GAIN)
        .value("INTEGRAL_LIMIT", SCR::TCSCommandId::INTEGRAL_LIMIT)
        .value("CONTROL_LOWER_LIMIT", SCR::TCSCommandId::CONTROL_LOWER_LIMIT)
        .value("CONTROL_UPPER_LIMIT", SCR::TCSCommandId::CONTROL_UPPER_LIMIT)
        .value("ERROR_DEADBAND", SCR::TCSCommandId::ERROR_DEADBAND)
        .value("ERROR_TRANSITION_BAND", SCR::TCSCommandId::ERROR_TRANSITION_BAND)
        .value("SAMPLING_INTERVAL", SCR::TCSCommandId::SAMPLING_INTERVAL)
        .value("RUN_START", SCR::TCSCommandId::RUN_START)
        .value("RUN_STOP", SCR::TCSCommandId::RUN_STOP)
        .value("PROCESS_VALUE_WEIGHT", SCR::TCSCommandId::PROCESS_VALUE_WEIGHT)
        .export_values()
        ;
    pybind11::class_<SCR::TCSCommand>(m, "TCSCommand")
        .def(pybind11::init<enum SCR::TCSCommandId, std::int32_t, double>())
        .def_readwrite("id", &SCR::TCSCommand::id)
        .def_readwrite("idata", &SCR::TCSCommand::idata)
        .def_readwrite("data", &SCR::TCSCommand::data)
        ;
    pybind11::class_<SCR::PyTCSData>(m, "TCSData")
        .def(pybind11::init<>())
        .def_readwrite("timestamp", &SCR::PyTCSData::timestamp)
        .def_readwrite("process_value", &SCR::PyTCSData::process_value)
        .def_readwrite("setpoint_value", &SCR::PyTCSData::setpoint_value)
        .def_readwrite("offset_value", &SCR::PyTCSData::offset_value)
        .def_readwrite("control_value", &SCR::PyTCSData::control_value)
        .def_readwrite("proportional_gain", &SCR::PyTCSData::proportional_gain)
        .def_readwrite("integral_gain", &SCR::PyTCSData::integral_gain)
        .def_readwrite("derivative_gain", &SCR::PyTCSData::derivative_gain)
        .def_readwrite("integral_limit", &SCR::PyTCSData::integral_limit)
        .def_readwrite("control_lower_limit", &SCR::PyTCSData::control_lower_limit)
        .def_readwrite("control_upper_limit", &SCR::PyTCSData::control_upper_limit)
        .def_readwrite("error_deadband", &SCR::PyTCSData::error_deadband)
        .def_readwrite("error_transition_band", &SCR::PyTCSData::error_transition_band)
        .def_readwrite("sampling_interval", &SCR::PyTCSData::sampling_interval)
        .def_readwrite("system_state", &SCR::PyTCSData::system_state)
        .def_readwrite("process_value_weights", &SCR::PyTCSData::process_value_weights)
        ;
    pybind11::class_<SCR::TCSIPC>(m, "TCSIPC")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &SCR::TCSIPC::enqueue_command, pybind11::arg("command"), pybind11::arg("priority") = 0)
        .def("dequeue_command", &SCR::TCSIPC::dequeue_command)
        .def("ref_data", pybind11::overload_cast<>(&SCR::TCSIPC::ref_data), pybind11::return_value_policy::reference)
        .def("cref_data", pybind11::overload_cast<>(&SCR::TCSIPC::ref_data, pybind11::const_), pybind11::return_value_policy::reference)
        ;
}
