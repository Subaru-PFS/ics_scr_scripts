#include <string>
#include <cstdint>
#include "pybind11/pybind11.h"
#include "pybind11/stl.h"
#include "smc_ccs_ipc.hh"

PYBIND11_MODULE(smc_ccs_ipc, m)
{
    pybind11::enum_<SMC::CCSStateId>(m, "CCSStateId")
        .value("OPEN_LOOP", SMC::CCSStateId::OPEN_LOOP)
        .value("CLOSED_LOOP", SMC::CCSStateId::CLOSED_LOOP)
        .export_values()
        ;
    pybind11::enum_<SMC::CCSCommandId>(m, "CCSCommandId")
        .value("SETPOINT_VALUE", SMC::CCSCommandId::SETPOINT_VALUE)
        .value("OFFSET_VALUE", SMC::CCSCommandId::OFFSET_VALUE)
        .value("PROPORTIONAL_GAIN", SMC::CCSCommandId::PROPORTIONAL_GAIN)
        .value("INTEGRAL_GAIN", SMC::CCSCommandId::INTEGRAL_GAIN)
        .value("DERIVATIVE_GAIN", SMC::CCSCommandId::DERIVATIVE_GAIN)
        .value("INTEGRAL_LIMIT", SMC::CCSCommandId::INTEGRAL_LIMIT)
        .value("BACK_CALCULATION_GAIN", SMC::CCSCommandId::BACK_CALCULATION_GAIN)
        .value("CONTROL_LIMIT", SMC::CCSCommandId::CONTROL_LIMIT)
        .value("CONTROL_HYSTERESIS", SMC::CCSCommandId::CONTROL_HYSTERESIS)
        .value("SAMPLING_INTERVAL", SMC::CCSCommandId::SAMPLING_INTERVAL)
        .value("RUN_START", SMC::CCSCommandId::RUN_START)
        .value("RUN_STOP", SMC::CCSCommandId::RUN_STOP)
        .export_values()
        ;
    pybind11::class_<SMC::CCSCommand>(m, "CCSCommand")
        .def(pybind11::init<enum SMC::CCSCommandId, std::int32_t, double>())
        .def_readwrite("id", &SMC::CCSCommand::id)
        .def_readwrite("idata", &SMC::CCSCommand::idata)
        .def_readwrite("data", &SMC::CCSCommand::data)
        ;
    pybind11::class_<SMC::PyCCSData>(m, "CCSData")
        .def(pybind11::init<>())
        .def_readonly("timestamp", &SMC::PyCCSData::timestamp)
        .def_readonly("process_value", &SMC::PyCCSData::process_value)
        .def_readonly("setpoint_value", &SMC::PyCCSData::setpoint_value)
        .def_readonly("offset_value", &SMC::PyCCSData::offset_value)
        .def_readonly("control_value", &SMC::PyCCSData::control_value)
        .def_readonly("proportional_gain", &SMC::PyCCSData::proportional_gain)
        .def_readonly("integral_gain", &SMC::PyCCSData::integral_gain)
        .def_readonly("derivative_gain", &SMC::PyCCSData::derivative_gain)
        .def_readonly("integral_limit", &SMC::PyCCSData::integral_limit)
        .def_readonly("back_calculation_gain", &SMC::PyCCSData::back_calculation_gain)
        .def_readonly("control_limit", &SMC::PyCCSData::control_limit)
        .def_readonly("control_hysteresis", &SMC::PyCCSData::control_hysteresis)
        .def_readonly("sampling_interval", &SMC::PyCCSData::sampling_interval)
        .def_readonly("system_state", &SMC::PyCCSData::system_state)
        ;
    pybind11::class_<SMC::CCSIPC>(m, "CCSIPC")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &SMC::CCSIPC::enqueue_command)
        .def("dequeue_command", &SMC::CCSIPC::dequeue_command)
        .def("copy_data", &SMC::CCSIPC::copy_data)
        ;
}
