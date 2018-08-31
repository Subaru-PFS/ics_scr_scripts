#include <string>
#include <cstdint>
#include "pybind11/pybind11.h"
#include "scr_tms_ipc.hh"

PYBIND11_MODULE(scr_tms_ipc, m)
{
    pybind11::module::import("std_array");
    pybind11::module::import("std_ctime");
    pybind11::enum_<SCR::TMSCommandId>(m, "TMSCommandId")
        .value("SET_WEIGHT", SCR::TMSCommandId::SET_WEIGHT)
        .export_values()
        ;
    pybind11::class_<SCR::TMSCommand>(m, "TMSCommand")
        .def(pybind11::init<enum SCR::TMSCommandId, std::int32_t, double>())
        .def_readwrite("id", &SCR::TMSCommand::id)
        .def_readwrite("idata", &SCR::TMSCommand::idata)
        .def_readwrite("data", &SCR::TMSCommand::data)
        ;
    pybind11::class_<SCR::PyTMSData>(m, "TMSData")
        .def(pybind11::init<>())
        .def_readwrite("timestamp", &SCR::PyTMSData::timestamp)
        .def_readwrite("process_temperature", &SCR::PyTMSData::process_temperature)
        .def_readwrite("temperature_weights", &SCR::PyTMSData::temperature_weights)
        ;
    pybind11::class_<SCR::TMSIPC>(m, "TMSIPC")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &SCR::TMSIPC::enqueue_command)
        .def("dequeue_command", &SCR::TMSIPC::dequeue_command)
        .def("ref_data", pybind11::overload_cast<>(&SCR::TMSIPC::ref_data), pybind11::return_value_policy::reference)
        .def("cref_data", pybind11::overload_cast<>(&SCR::TMSIPC::ref_data, pybind11::const_), pybind11::return_value_policy::reference)
        .def("copy_data", &SCR::TMSIPC::copy_data)
        ;
}
