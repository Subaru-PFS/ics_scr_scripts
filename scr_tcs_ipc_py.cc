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
        .value("BACK_CALCULATION_GAIN", SCR::TCSCommandId::BACK_CALCULATION_GAIN)
        .value("CONTROL_LIMIT", SCR::TCSCommandId::CONTROL_LIMIT)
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
        .def("json", [](const SCR::PyTCSData& self) {
                pybind11::list l;
                for (const auto& x: self.process_value_weights)
                    l.append(x);
                using namespace pybind11::literals;
                return pybind11::dict(
                    "timestamp"_a = pybind11::cast(self.timestamp).attr("json")(),
                    "process_value"_a = self.process_value,
                    "setpoint_value"_a = self.setpoint_value,
                    "offset_value"_a = self.offset_value,
                    "control_value"_a = self.control_value,
                    "proportional_gain"_a = self.proportional_gain,
                    "integral_gain"_a = self.integral_gain,
                    "derivative_gain"_a = self.derivative_gain,
                    "integral_limit"_a = self.integral_limit,
                    "back_calculation_gain"_a = self.back_calculation_gain,
                    "control_limit"_a = self.control_limit,
                    "error_deadband"_a = self.error_deadband,
                    "error_transition_band"_a = self.error_transition_band,
                    "sampling_interval"_a = self.sampling_interval,
                    "system_state"_a = self.system_state,
                    "process_value_weights"_a = l
                    );
            })
        .def_readwrite("timestamp", &SCR::PyTCSData::timestamp)
        .def_readwrite("process_value", &SCR::PyTCSData::process_value)
        .def_readwrite("setpoint_value", &SCR::PyTCSData::setpoint_value)
        .def_readwrite("offset_value", &SCR::PyTCSData::offset_value)
        .def_readwrite("control_value", &SCR::PyTCSData::control_value)
        .def_readwrite("proportional_gain", &SCR::PyTCSData::proportional_gain)
        .def_readwrite("integral_gain", &SCR::PyTCSData::integral_gain)
        .def_readwrite("derivative_gain", &SCR::PyTCSData::derivative_gain)
        .def_readwrite("integral_limit", &SCR::PyTCSData::integral_limit)
        .def_readwrite("back_calculation_gain", &SCR::PyTCSData::back_calculation_gain)
        .def_readwrite("control_limit", &SCR::PyTCSData::control_limit)
        .def_readwrite("error_deadband", &SCR::PyTCSData::error_deadband)
        .def_readwrite("error_transition_band", &SCR::PyTCSData::error_transition_band)
        .def_readwrite("sampling_interval", &SCR::PyTCSData::sampling_interval)
        .def_readwrite("system_state", &SCR::PyTCSData::system_state)
        .def_readwrite("process_value_weights", &SCR::PyTCSData::process_value_weights)
        ;
    pybind11::class_<SCR::TCSIPC>(m, "TCSIPC")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &SCR::TCSIPC::enqueue_command)
        .def("dequeue_command", &SCR::TCSIPC::dequeue_command)
        .def("ref_data", pybind11::overload_cast<>(&SCR::TCSIPC::ref_data), pybind11::return_value_policy::reference)
        .def("cref_data", pybind11::overload_cast<>(&SCR::TCSIPC::ref_data, pybind11::const_), pybind11::return_value_policy::reference)
        ;
}
