#include <string>
#include <cstdint>
#include "pybind11/pybind11.h"
#include "pybind11/stl.h"
#include "eaton_pdu_ipc.hh"

PYBIND11_MODULE(eaton_pdu_ipc, m)
{
    pybind11::enum_<Eaton::PDUCommandId>(m, "PDUCommandId")
        .value("SET_STATE", Eaton::PDUCommandId::SET_STATE)
        .value("TURN_ON", Eaton::PDUCommandId::TURN_ON)
        .value("TURN_OFF", Eaton::PDUCommandId::TURN_OFF)
        .export_values()
        ;
    pybind11::class_<Eaton::PDUCommand>(m, "PDUCommand")
        .def(pybind11::init<enum Eaton::PDUCommandId, std::int32_t, std::int32_t>())
        .def_readwrite("id", &Eaton::PDUCommand::id)
        .def_readwrite("data1", &Eaton::PDUCommand::data1)
        .def_readwrite("data2", &Eaton::PDUCommand::data2)
        ;
    pybind11::class_<Eaton::PyPDUData>(m, "PDUData")
        .def(pybind11::init<>())
        .def_readonly("timestamp", &Eaton::PyPDUData::timestamp)
        .def_readonly("states", &Eaton::PyPDUData::states)
        ;
    pybind11::class_<Eaton::PDUIPC>(m, "PDUIPC")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &Eaton::PDUIPC::enqueue_command)
        .def("dequeue_command", &Eaton::PDUIPC::dequeue_command)
        .def("copy_data", &Eaton::PDUIPC::copy_data)
        ;
}
