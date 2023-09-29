#include <string>
#include "pybind11/pybind11.h"
#include "mhs_enu_ipc.hh"

using namespace MHS::IPC;

PYBIND11_MODULE(mhs_enu_ipc, m)
{
    pybind11::module::import("std_array");
    pybind11::module::import("std_ctime");
    auto p = pybind11::class_<ENU>(m, "ENU")
        .def(pybind11::init<const std::string&>())
        .def("ref_data", pybind11::overload_cast<>(&ENU::ref_data), pybind11::return_value_policy::reference)
        .def("cref_data", pybind11::overload_cast<>(&ENU::ref_data, pybind11::const_), pybind11::return_value_policy::reference)
        ;
    pybind11::class_<ENU::PyData>(p, "Data")
        .def(pybind11::init<>())
        .def_readwrite("temps", &ENU::PyData::temps)
        .def_readwrite("timestamp", &ENU::PyData::timestamp)
        ;
}
