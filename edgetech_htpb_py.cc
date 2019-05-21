#include <string>
#include "pybind11/pybind11.h"
#include "pybind11/stl.h"
#include "edgetech_htpb.hh"

PYBIND11_MODULE(edgetech_htpb, m)
{
    pybind11::class_<Edgetech::HTPB>(m, "HTPB")
        .def(pybind11::init<const std::string&, const std::string&>())
        .def(pybind11::init<const std::string&, const std::string&, long>())
        .def("get_data", &Edgetech::HTPB::get_data)
        ;
}
