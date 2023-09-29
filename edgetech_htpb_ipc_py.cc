#include <string>
#include "pybind11/pybind11.h"
#include "pybind11_stl.h"
#include "edgetech_htpb_ipc.hh"

using namespace Edgetech::IPC;

PYBIND11_MODULE(edgetech_htpb_ipc, m)
{
    pybind11::module::import("std_array");
    pybind11::module::import("std_ctime");
    auto p = pybind11::class_<HTPB>(m, "HTPB")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &HTPB::enqueue_command, pybind11::arg("command"), pybind11::arg("priority") = 0)
        .def("dequeue_command", &HTPB::dequeue_command)
        .def("ref_data", pybind11::overload_cast<>(&HTPB::ref_data), pybind11::return_value_policy::reference)
        .def("cref_data", pybind11::overload_cast<>(&HTPB::ref_data, pybind11::const_), pybind11::return_value_policy::reference)
        ;
    pybind11::class_<HTPB::NoOperation>(p, "NoOperation")
        .def(pybind11::init<>())
        ;
    pybind11::class_<HTPB::Acquire>(p, "Acquire")
        .def(pybind11::init<>())
        ;
    pybind11::class_<HTPB::PyData>(p, "Data")
        .def(pybind11::init<>())
        .def_readwrite("readings", &HTPB::PyData::readings)
        .def_readwrite("timestamp", &HTPB::PyData::timestamp)
        ;
}
