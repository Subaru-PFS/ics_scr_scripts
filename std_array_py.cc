#include <array>
#include <cstddef>
#include <cstdint>
#include "pybind11/pybind11.h"
#include "pybind11/stl.h"

PYBIND11_MAKE_OPAQUE(std::array<std::int16_t, 16>)
PYBIND11_MAKE_OPAQUE(std::array<std::int32_t, 8>)
PYBIND11_MAKE_OPAQUE(std::array<std::int32_t, 16>)
PYBIND11_MAKE_OPAQUE(std::array<double, 8>)
PYBIND11_MAKE_OPAQUE(std::array<double, 60>)

PYBIND11_MODULE(std_array, m)
{
    pybind11::class_<std::array<std::int16_t, 16> >(m, "array_int16_16")
        .def(pybind11::init<>())
        .def("__len__", [](const std::array<std::int16_t, 16>& m) { return m.size(); })
        .def("__iter__", [](std::array<std::int16_t, 16>& m) { return pybind11::make_iterator(m.begin(), m.end()); }, pybind11::keep_alive<0, 1>())
        .def("__getitem__", [](const std::array<std::int16_t, 16>& m, std::size_t i) { return m[i]; })
        .def("__setitem__", [](std::array<std::int16_t, 16>& m, std::size_t i, std::int16_t v) { m[i] = v; })
        ;
    pybind11::class_<std::array<std::int32_t, 8> >(m, "array_int32_8")
        .def(pybind11::init<>())
        .def("__len__", [](const std::array<std::int32_t, 8>& m) { return m.size(); })
        .def("__iter__", [](std::array<std::int32_t, 8>& m) { return pybind11::make_iterator(m.begin(), m.end()); }, pybind11::keep_alive<0, 1>())
        .def("__getitem__", [](const std::array<std::int32_t, 8>& m, std::size_t i) { return m[i]; })
        .def("__setitem__", [](std::array<std::int32_t, 8>& m, std::size_t i, std::int32_t v) { m[i] = v; })
        ;
    pybind11::class_<std::array<std::int32_t, 16> >(m, "array_int32_16")
        .def(pybind11::init<>())
        .def("__len__", [](const std::array<std::int32_t, 16>& m) { return m.size(); })
        .def("__iter__", [](std::array<std::int32_t, 16>& m) { return pybind11::make_iterator(m.begin(), m.end()); }, pybind11::keep_alive<0, 1>())
        .def("__getitem__", [](const std::array<std::int32_t, 16>& m, std::size_t i) { return m[i]; })
        .def("__setitem__", [](std::array<std::int32_t, 16>& m, std::size_t i, std::int32_t v) { m[i] = v; })
        ;
    pybind11::class_<std::array<double, 8> >(m, "array_double_8")
        .def(pybind11::init<>())
        .def("__len__", [](const std::array<double, 8>& m) { return m.size(); })
        .def("__iter__", [](std::array<double, 8>& m) { return pybind11::make_iterator(m.begin(), m.end()); }, pybind11::keep_alive<0, 1>())
        .def("__getitem__", [](const std::array<double, 8>& m, std::size_t i) { return m[i]; })
        .def("__setitem__", [](std::array<double, 8>& m, std::size_t i, double v) { m[i] = v; })
        ;
    pybind11::class_<std::array<double, 60> >(m, "array_double_60")
        .def(pybind11::init<>())
        .def("__len__", [](const std::array<double, 60>& m) { return m.size(); })
        .def("__iter__", [](std::array<double, 60>& m) { return pybind11::make_iterator(m.begin(), m.end()); }, pybind11::keep_alive<0, 1>())
        .def("__getitem__", [](const std::array<double, 60>& m, std::size_t i) { return m[i]; })
        .def("__setitem__", [](std::array<double, 60>& m, std::size_t i, double v) { m[i] = v; })
        ;
}
