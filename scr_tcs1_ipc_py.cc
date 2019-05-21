#include <string>
#include <cstdint>
#include "pybind11/pybind11.h"
#include "scr_tcs1_ipc.hh"

PYBIND11_MODULE(scr_tcs1_ipc, m)
{
    pybind11::module::import("std_array");
    pybind11::module::import("std_ctime");
    pybind11::enum_<SCR::TCS1StateId>(m, "TCS1StateId")
        .value("OPEN_LOOP", SCR::TCS1StateId::OPEN_LOOP)
        .value("CLOSED_LOOP", SCR::TCS1StateId::CLOSED_LOOP)
        .export_values()
        ;
    pybind11::enum_<SCR::TCS1CommandId>(m, "TCS1CommandId")
        .value("SETPOINT_VALUE", SCR::TCS1CommandId::SETPOINT_VALUE)
        .value("OFFSET_VALUE", SCR::TCS1CommandId::OFFSET_VALUE)
        .value("PROPORTIONAL_GAIN", SCR::TCS1CommandId::PROPORTIONAL_GAIN)
        .value("INTEGRAL_GAIN", SCR::TCS1CommandId::INTEGRAL_GAIN)
        .value("DERIVATIVE_GAIN", SCR::TCS1CommandId::DERIVATIVE_GAIN)
        .value("INTEGRAL_LIMIT", SCR::TCS1CommandId::INTEGRAL_LIMIT)
        .value("BACK_CALCULATION_GAIN", SCR::TCS1CommandId::BACK_CALCULATION_GAIN)
        .value("CONTROL_LIMIT", SCR::TCS1CommandId::CONTROL_LIMIT)
        .value("SAMPLING_INTERVAL", SCR::TCS1CommandId::SAMPLING_INTERVAL)
        .value("RUN_START", SCR::TCS1CommandId::RUN_START)
        .value("RUN_STOP", SCR::TCS1CommandId::RUN_STOP)
        .value("PROCESS_VALUE_WEIGHT", SCR::TCS1CommandId::PROCESS_VALUE_WEIGHT)
        .export_values()
        ;
    pybind11::class_<SCR::TCS1Command>(m, "TCS1Command")
        .def(pybind11::init<enum SCR::TCS1CommandId, std::int32_t, double>())
        .def_readwrite("id", &SCR::TCS1Command::id)
        .def_readwrite("idata", &SCR::TCS1Command::idata)
        .def_readwrite("data", &SCR::TCS1Command::data)
        ;
    pybind11::class_<SCR::PyTCS1Data>(m, "TCS1Data")
        .def(pybind11::init<>())
        .def("json", [](const SCR::PyTCS1Data& self) {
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
                    "sampling_interval"_a = self.sampling_interval,
                    "system_state"_a = self.system_state,
                    "process_value_weights"_a = l
                    );
            })
        .def_readwrite("timestamp", &SCR::PyTCS1Data::timestamp)
        .def_readwrite("process_value", &SCR::PyTCS1Data::process_value)
        .def_readwrite("setpoint_value", &SCR::PyTCS1Data::setpoint_value)
        .def_readwrite("offset_value", &SCR::PyTCS1Data::offset_value)
        .def_readwrite("control_value", &SCR::PyTCS1Data::control_value)
        .def_readwrite("proportional_gain", &SCR::PyTCS1Data::proportional_gain)
        .def_readwrite("integral_gain", &SCR::PyTCS1Data::integral_gain)
        .def_readwrite("derivative_gain", &SCR::PyTCS1Data::derivative_gain)
        .def_readwrite("integral_limit", &SCR::PyTCS1Data::integral_limit)
        .def_readwrite("back_calculation_gain", &SCR::PyTCS1Data::back_calculation_gain)
        .def_readwrite("control_limit", &SCR::PyTCS1Data::control_limit)
        .def_readwrite("sampling_interval", &SCR::PyTCS1Data::sampling_interval)
        .def_readwrite("system_state", &SCR::PyTCS1Data::system_state)
        .def_readwrite("process_value_weights", &SCR::PyTCS1Data::process_value_weights)
        ;
    pybind11::class_<SCR::TCS1IPC>(m, "TCS1IPC")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &SCR::TCS1IPC::enqueue_command)
        .def("dequeue_command", &SCR::TCS1IPC::dequeue_command)
        .def("ref_data", pybind11::overload_cast<>(&SCR::TCS1IPC::ref_data), pybind11::return_value_policy::reference)
        .def("cref_data", pybind11::overload_cast<>(&SCR::TCS1IPC::ref_data, pybind11::const_), pybind11::return_value_policy::reference)
        ;
}
