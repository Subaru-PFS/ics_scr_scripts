#include <ctime>
#include "pybind11/pybind11.h"

PYBIND11_MODULE(std_ctime, m)
{
    pybind11::class_<::timespec>(m, "timespec")
        .def(pybind11::init<>())
        .def_readwrite("tv_sec", &::timespec::tv_sec)
        .def_readwrite("tv_nsec", &::timespec::tv_nsec)
        ;
}
