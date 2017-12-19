#include <string>
#include <cstdint>
#include "pybind11/pybind11.h"
#include "pybind11/stl.h"
#include "eaton_pdu_ipc.hh"

PYBIND11_MODULE(eaton_pdu_ipc, m)
{
    pybind11::enum_<ETN::PDUCommandId>(m, "PDUCommandId")
        .value("SET_STATE", ETN::PDUCommandId::SET_STATE)
        .value("TURN_ON", ETN::PDUCommandId::TURN_ON)
        .value("TURN_OFF", ETN::PDUCommandId::TURN_OFF)
        .export_values()
        ;
    pybind11::class_<ETN::PDUCommand>(m, "PDUCommand")
        .def(pybind11::init<enum ETN::PDUCommandId, std::int32_t, std::int32_t>())
        .def_readwrite("id", &ETN::PDUCommand::id)
        .def_readwrite("data1", &ETN::PDUCommand::data1)
        .def_readwrite("data2", &ETN::PDUCommand::data2)
        ;
    pybind11::class_<ETN::PyPDUData>(m, "PDUData")
        .def(pybind11::init<>())
        .def_readonly("timestamp", &ETN::PyPDUData::timestamp)
        .def_readonly("states", &ETN::PyPDUData::states)
        ;
    pybind11::class_<ETN::PDUIPC>(m, "PDUIPC")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &ETN::PDUIPC::enqueue_command)
        .def("dequeue_command", &ETN::PDUIPC::dequeue_command)
        .def("copy_data", &ETN::PDUIPC::copy_data)
        ;
}
