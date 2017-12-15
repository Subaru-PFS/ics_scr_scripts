#include <string>
#include <cstdint>
#include "pybind11/pybind11.h"
#include "pybind11/stl.h"
#include "keysight_34972a_34901a_ipc.hh"

PYBIND11_MODULE(keysight_34972a_34901a_ipc, m)
{
    pybind11::enum_<Keysight::DAQCommandId>(m, "DAQCommandId")
        .value("TRIGGER", Keysight::DAQCommandId::TRIGGER)
        .export_values()
        ;
    pybind11::class_<Keysight::DAQCommand>(m, "DAQCommand")
        .def(pybind11::init<enum Keysight::DAQCommandId, std::int32_t>())
        .def_readwrite("id", &Keysight::DAQCommand::id)
        .def_readwrite("data", &Keysight::DAQCommand::data)
        ;
    pybind11::class_<Keysight::PyDAQData>(m, "DAQData")
        .def(pybind11::init<>())
        .def_readonly("timestamp", &Keysight::PyDAQData::timestamp)
        .def_readonly("readings", &Keysight::PyDAQData::readings)
        ;
    pybind11::class_<Keysight::DAQIPC>(m, "DAQIPC")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &Keysight::DAQIPC::enqueue_command)
        .def("dequeue_command", &Keysight::DAQIPC::dequeue_command)
        .def("copy_data", &Keysight::DAQIPC::copy_data)
        ;
}
