#include <string>
#include "pybind11/pybind11.h"
#include "pybind11_stl.h"
#include "keys_34972a_34901a_ipc.hh"

using namespace KEYS::IPC;

PYBIND11_MODULE(keys_34972a_34901a_ipc, m)
{
    pybind11::module::import("std_array");
    pybind11::module::import("std_ctime");
    auto p = pybind11::class_<DAQ>(m, "DAQ")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &DAQ::enqueue_command, pybind11::arg("command"), pybind11::arg("priority") = 0)
        .def("dequeue_command", &DAQ::dequeue_command)
        .def("ref_data", pybind11::overload_cast<>(&DAQ::ref_data), pybind11::return_value_policy::reference)
        .def("cref_data", pybind11::overload_cast<>(&DAQ::ref_data, pybind11::const_), pybind11::return_value_policy::reference)
        ;
    pybind11::class_<DAQ::NoOperation>(p, "NoOperation")
        .def(pybind11::init<>())
        ;
    pybind11::class_<DAQ::Acquire>(p, "Acquire")
        .def(pybind11::init<>())
        ;
    pybind11::class_<DAQ::PyData>(p, "Data")
        .def(pybind11::init<>())
        .def_readwrite("readings", &DAQ::PyData::readings)
        .def_readwrite("timestamp", &DAQ::PyData::timestamp)
        ;
}
