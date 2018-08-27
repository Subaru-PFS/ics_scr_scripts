#include <array>
#include <cstddef>
#include "pybind11/pybind11.h"
#include "pybind11/stl.h"

PYBIND11_MAKE_OPAQUE(std::array<double, 8>)

PYBIND11_MODULE(std_array, m)
{
    pybind11::class_<std::array<double, 8> >(m, "array_double_8")
        .def(pybind11::init<>())
        .def("__len__", [](const std::array<double, 8>& m) { return m.size(); })
        .def("__iter__", [](std::array<double, 8>& m) { return pybind11::make_iterator(m.begin(), m.end()); }, pybind11::keep_alive<0, 1>())
        .def("__getitem__", [](const std::array<double, 8>& m, std::size_t i) { return m[i]; })
        .def("__setitem__", [](std::array<double, 8>& m, std::size_t i, double v) { m[i] = v; })
        ;
}
