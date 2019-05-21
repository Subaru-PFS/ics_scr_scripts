#include <array>
#include <cstddef>
#include <cstdint>
#include "pybind11/pybind11.h"

PYBIND11_MAKE_OPAQUE(std::array<std::int16_t, 16>)
PYBIND11_MAKE_OPAQUE(std::array<std::int32_t, 8>)
PYBIND11_MAKE_OPAQUE(std::array<std::int32_t, 16>)
PYBIND11_MAKE_OPAQUE(std::array<double, 3>)
PYBIND11_MAKE_OPAQUE(std::array<double, 8>)
PYBIND11_MAKE_OPAQUE(std::array<double, 20>)
PYBIND11_MAKE_OPAQUE(std::array<double, 60>)
PYBIND11_MAKE_OPAQUE(std::array<double, 80>)

PYBIND11_MODULE(std_array, m)
{
    pybind11::class_<std::array<std::int16_t, 16> >(m, "array_int16_16")
        .def(pybind11::init<>())
        .def("json", [](const std::array<std::int16_t, 16>& self) { pybind11::list l; for (const auto& x: self) l.append(x); return l; })
        .def("__len__", [](const std::array<std::int16_t, 16>& self) { return self.size(); })
        .def("__iter__", [](std::array<std::int16_t, 16>& self) { return pybind11::make_iterator(self.begin(), self.end()); }, pybind11::keep_alive<0, 1>())
        .def("__getitem__", [](const std::array<std::int16_t, 16>& self, std::size_t pos) { return self[pos]; })
        .def("__setitem__", [](std::array<std::int16_t, 16>& self, std::size_t pos, std::int16_t value) { self[pos] = value; })
        ;
    pybind11::class_<std::array<std::int32_t, 8> >(m, "array_int32_8")
        .def(pybind11::init<>())
        .def("json", [](const std::array<std::int32_t, 8>& self) { pybind11::list l; for (const auto& x: self) l.append(x); return l; })
        .def("__len__", [](const std::array<std::int32_t, 8>& self) { return self.size(); })
        .def("__iter__", [](std::array<std::int32_t, 8>& self) { return pybind11::make_iterator(self.begin(), self.end()); }, pybind11::keep_alive<0, 1>())
        .def("__getitem__", [](const std::array<std::int32_t, 8>& self, std::size_t pos) { return self[pos]; })
        .def("__setitem__", [](std::array<std::int32_t, 8>& self, std::size_t pos, std::int32_t value) { self[pos] = value; })
        ;
    pybind11::class_<std::array<std::int32_t, 16> >(m, "array_int32_16")
        .def(pybind11::init<>())
        .def("json", [](const std::array<std::int32_t, 16>& self) { pybind11::list l; for (const auto& x: self) l.append(x); return l; })
        .def("__len__", [](const std::array<std::int32_t, 16>& self) { return self.size(); })
        .def("__iter__", [](std::array<std::int32_t, 16>& self) { return pybind11::make_iterator(self.begin(), self.end()); }, pybind11::keep_alive<0, 1>())
        .def("__getitem__", [](const std::array<std::int32_t, 16>& self, std::size_t pos) { return self[pos]; })
        .def("__setitem__", [](std::array<std::int32_t, 16>& self, std::size_t pos, std::int32_t value) { self[pos] = value; })
        ;
    pybind11::class_<std::array<double, 3> >(m, "array_double_3")
        .def(pybind11::init<>())
        .def("json", [](const std::array<double, 3>& self) { pybind11::list l; for (const auto& x: self) l.append(x); return l; })
        .def("__len__", [](const std::array<double, 3>& self) { return self.size(); })
        .def("__iter__", [](std::array<double, 3>& self) { return pybind11::make_iterator(self.begin(), self.end()); }, pybind11::keep_alive<0, 1>())
        .def("__getitem__", [](const std::array<double, 3>& self, std::size_t pos) { return self[pos]; })
        .def("__setitem__", [](std::array<double, 3>& self, std::size_t pos, double value) { self[pos] = value; })
        ;
    pybind11::class_<std::array<double, 8> >(m, "array_double_8")
        .def(pybind11::init<>())
        .def("json", [](const std::array<double, 8>& self) { pybind11::list l; for (const auto& x: self) l.append(x); return l; })
        .def("__len__", [](const std::array<double, 8>& self) { return self.size(); })
        .def("__iter__", [](std::array<double, 8>& self) { return pybind11::make_iterator(self.begin(), self.end()); }, pybind11::keep_alive<0, 1>())
        .def("__getitem__", [](const std::array<double, 8>& self, std::size_t pos) { return self[pos]; })
        .def("__setitem__", [](std::array<double, 8>& self, std::size_t pos, double value) { self[pos] = value; })
        ;
    pybind11::class_<std::array<double, 20> >(m, "array_double_20")
        .def(pybind11::init<>())
        .def("json", [](const std::array<double, 20>& self) { pybind11::list l; for (const auto& x: self) l.append(x); return l; })
        .def("__len__", [](const std::array<double, 20>& self) { return self.size(); })
        .def("__iter__", [](std::array<double, 20>& self) { return pybind11::make_iterator(self.begin(), self.end()); }, pybind11::keep_alive<0, 1>())
        .def("__getitem__", [](const std::array<double, 20>& self, std::size_t pos) { return self[pos]; })
        .def("__setitem__", [](std::array<double, 20>& self, std::size_t pos, double value) { self[pos] = value; })
        ;
    pybind11::class_<std::array<double, 60> >(m, "array_double_60")
        .def(pybind11::init<>())
        .def("json", [](const std::array<double, 60>& self) { pybind11::list l; for (const auto& x: self) l.append(x); return l; })
        .def("__len__", [](const std::array<double, 60>& self) { return self.size(); })
        .def("__iter__", [](std::array<double, 60>& self) { return pybind11::make_iterator(self.begin(), self.end()); }, pybind11::keep_alive<0, 1>())
        .def("__getitem__", [](const std::array<double, 60>& self, std::size_t pos) { return self[pos]; })
        .def("__setitem__", [](std::array<double, 60>& self, std::size_t pos, double value) { self[pos] = value; })
        ;
    pybind11::class_<std::array<double, 80> >(m, "array_double_80")
        .def(pybind11::init<>())
        .def("json", [](const std::array<double, 80>& self) { pybind11::list l; for (const auto& x: self) l.append(x); return l; })
        .def("__len__", [](const std::array<double, 80>& self) { return self.size(); })
        .def("__iter__", [](std::array<double, 80>& self) { return pybind11::make_iterator(self.begin(), self.end()); }, pybind11::keep_alive<0, 1>())
        .def("__getitem__", [](const std::array<double, 80>& self, std::size_t pos) { return self[pos]; })
        .def("__setitem__", [](std::array<double, 80>& self, std::size_t pos, double value) { self[pos] = value; })
        ;
}
