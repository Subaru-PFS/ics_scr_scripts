#include <ctime>
#include "pybind11/pybind11.h"

PYBIND11_MODULE(std_ctime, m)
{
    pybind11::class_<::timespec>(m, "timespec")
        .def(pybind11::init<>())
        .def(pybind11::init<std::time_t, long>())
        .def("__eq__", [](const ::timespec& self, const ::timespec& other) { return self.tv_sec == other.tv_sec && self.tv_nsec == other.tv_nsec; })
        .def_readwrite("tv_sec", &::timespec::tv_sec)
        .def_readwrite("tv_nsec", &::timespec::tv_nsec)
        ;
}
