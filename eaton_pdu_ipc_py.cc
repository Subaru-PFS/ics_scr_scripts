#include <string>
#include <cstdint>
#include "pybind11/pybind11.h"
#include "pybind11/stl.h"
#include "eaton_epdu_ipc.hh"

PYBIND11_MODULE(eaton_epdu_ipc, m)
{
    pybind11::enum_<Eaton::EPDUCommandId>(m, "EPDUCommandId")
        .value("SET_STATE", Eaton::EPDUCommandId::SET_STATE)
        .value("TURN_ON", Eaton::EPDUCommandId::TURN_ON)
        .value("TURN_OFF", Eaton::EPDUCommandId::TURN_OFF)
        .export_values()
        ;
    pybind11::class_<Eaton::EPDUCommand>(m, "EPDUCommand")
        .def(pybind11::init<enum Eaton::EPDUCommandId, std::int32_t, std::int32_t>())
        .def_readwrite("id", &Eaton::EPDUCommand::id)
        .def_readwrite("data1", &Eaton::EPDUCommand::data1)
        .def_readwrite("data2", &Eaton::EPDUCommand::data2)
        ;
    pybind11::class_<Eaton::PyEPDUData>(m, "EPDUData")
        .def(pybind11::init<>())
        .def_readonly("timestamp", &Eaton::PyEPDUData::timestamp)
        .def_readonly("states", &Eaton::PyEPDUData::states)
        ;
    pybind11::class_<Eaton::EPDUIPC>(m, "EPDUIPC")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &Eaton::EPDUIPC::enqueue_command)
        .def("dequeue_command", &Eaton::EPDUIPC::dequeue_command)
        .def("copy_data", &Eaton::EPDUIPC::copy_data)
        ;
}
