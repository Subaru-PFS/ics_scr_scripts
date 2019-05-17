#include <string>
#include <ctime>
#include "pybind11/pybind11.h"
#include "pybind11/stl.h"
#include "sensatronics.hh"

PYBIND11_MODULE(sensatronics, m)
{
    pybind11::class_<Sensatronics::U4>(m, "U4")
        .def(pybind11::init<const std::string&>())
        .def(pybind11::init<const std::string&, std::time_t>())
        .def("get_data", &Sensatronics::U4::get_data)
        ;
    pybind11::class_<Sensatronics::U16>(m, "U16")
        .def(pybind11::init<const std::string&>())
        .def(pybind11::init<const std::string&, std::time_t>())
        .def("get_data", &Sensatronics::U16::get_data)
        ;
}
