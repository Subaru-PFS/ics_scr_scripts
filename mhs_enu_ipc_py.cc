#include <array>
#include <string>
#include <cstdint>
#include <ctime>
#include "pybind11/pybind11.h"
#include "pybind11/stl.h"
#include "mhs_enu_ipc.hh"

PYBIND11_MAKE_OPAQUE(std::array<double, 8>)

PYBIND11_MODULE(mhs_enu_ipc, m)
{
    pybind11::class_<::timespec>(m, "timespec")
        .def(pybind11::init<>())
        .def_readwrite("tv_sec", &::timespec::tv_sec)
        .def_readwrite("tv_nsec", &::timespec::tv_nsec)
        ;
    pybind11::class_<std::array<double, 8> >(m, "array_of_double_of_length_8")
        .def(pybind11::init<>())
        .def("__len__", [](const std::array<double, 8>& m) { return m.size(); })
        .def("__iter__", [](std::array<double, 8>& m) { return pybind11::make_iterator(m.begin(), m.end()); }, pybind11::keep_alive<0, 1>())
        .def("__getitem__", [](const std::array<double, 8>& m, std::size_t i) { return m[i]; })
        .def("__setitem__", [](std::array<double, 8>& m, std::size_t i, double v) { m[i] = v; })
        ;
    pybind11::enum_<MHS::ENUCommandId>(m, "ENUCommandId")
        .value("NOP", MHS::ENUCommandId::NOP)
        .export_values()
        ;
    pybind11::class_<MHS::ENUCommand>(m, "ENUCommand")
        .def(pybind11::init<enum MHS::ENUCommandId, std::int32_t>())
        .def_readwrite("id", &MHS::ENUCommand::id)
        .def_readwrite("data", &MHS::ENUCommand::data)
        ;
    pybind11::class_<MHS::PyENUData>(m, "PyENUData", pybind11::buffer_protocol())
        .def(pybind11::init<>())
        .def_readwrite("timestamp", &MHS::PyENUData::timestamp)
        .def_readwrite("temps", &MHS::PyENUData::temps)
        ;
    pybind11::class_<MHS::ENUIPC>(m, "ENUIPC")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &MHS::ENUIPC::enqueue_command)
        .def("dequeue_command", &MHS::ENUIPC::dequeue_command)
        .def("ref_data", pybind11::overload_cast<>(&MHS::ENUIPC::ref_data), pybind11::return_value_policy::reference)
        .def("cref_data", pybind11::overload_cast<>(&MHS::ENUIPC::ref_data, pybind11::const_), pybind11::return_value_policy::reference)
        ;
}
