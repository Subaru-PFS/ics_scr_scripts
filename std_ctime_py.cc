#include <ctime>
#include "pybind11/pybind11.h"

PYBIND11_MODULE(std_ctime, m)
{
    pybind11::class_<::timespec>(m, "timespec")
        .def(pybind11::init<>())
        .def(pybind11::init<std::time_t, long>())
        .def("__eq__", [](const ::timespec& self, const ::timespec& other) {
                return self.tv_sec == other.tv_sec && self.tv_nsec == other.tv_nsec;
            })
        .def("__lt__", [](const ::timespec& self, const ::timespec& other) {
                return self.tv_sec < other.tv_sec || self.tv_sec == other.tv_sec && self.tv_nsec < other.tv_nsec;
            })
        .def("__le__", [](const ::timespec& self, const ::timespec& other) {
                return self.tv_sec < other.tv_sec || self.tv_sec == other.tv_sec && self.tv_nsec <= other.tv_nsec;
            })
        .def("json", [](const ::timespec& self) {
                using namespace pybind11::literals;
                return pybind11::dict(
                    "tv_sec"_a = self.tv_sec,
                    "tv_nsec"_a = self.tv_nsec
                    );
            })
        .def_readwrite("tv_sec", &::timespec::tv_sec)
        .def_readwrite("tv_nsec", &::timespec::tv_nsec)
        ;
}
