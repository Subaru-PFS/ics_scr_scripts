#include <string>
#include <cstdint>
#include "pybind11/pybind11.h"
#include "pybind11_stl.h"
#include "smc_hrz_ipc.hh"

using namespace SMC::IPC;

PYBIND11_MODULE(smc_hrz_ipc, m)
{
    pybind11::module::import("std_array");
    pybind11::module::import("std_ctime");
    auto p = pybind11::class_<HRZ>(m, "HRZ")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &HRZ::enqueue_command, pybind11::arg("command"), pybind11::arg("priority") = 0)
        .def("dequeue_command", &HRZ::dequeue_command)
        .def("ref_data", pybind11::overload_cast<>(&HRZ::ref_data), pybind11::return_value_policy::reference)
        .def("cref_data", pybind11::overload_cast<>(&HRZ::ref_data, pybind11::const_), pybind11::return_value_policy::reference)
        ;
    pybind11::class_<HRZ::NoOperation>(p, "NoOperation")
        .def(pybind11::init<>())
        ;
    pybind11::class_<HRZ::SetTemperature>(p, "SetTemperature")
        .def(pybind11::init<std::uint16_t>())
        .def_readwrite("data", &HRZ::SetTemperature::data)
        ;
    pybind11::class_<HRZ::SetFlowRate>(p, "SetFlowRate")
        .def(pybind11::init<std::uint16_t>())
        .def_readwrite("data", &HRZ::SetFlowRate::data)
        ;
    pybind11::class_<HRZ::RunStart>(p, "RunStart")
        .def(pybind11::init<>())
        ;
    pybind11::class_<HRZ::RunStop>(p, "RunStop")
        .def(pybind11::init<>())
        ;
    pybind11::class_<HRZ::PyData>(p, "Data")
        .def(pybind11::init<>())
        .def_readwrite("registers", &HRZ::PyData::registers)
        .def_readwrite("timestamp", &HRZ::PyData::timestamp)
        ;
}
