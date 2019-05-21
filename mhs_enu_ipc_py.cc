#include <string>
#include <cstdint>
#include "pybind11/pybind11.h"
#include "mhs_enu_ipc.hh"

PYBIND11_MODULE(mhs_enu_ipc, m)
{
    pybind11::module::import("std_array");
    pybind11::module::import("std_ctime");
    pybind11::enum_<MHS::ENUCommandId>(m, "ENUCommandId")
        .value("NOP", MHS::ENUCommandId::NOP)
        .export_values()
        ;
    pybind11::class_<MHS::ENUCommand>(m, "ENUCommand")
        .def(pybind11::init<enum MHS::ENUCommandId, std::int32_t>())
        .def_readwrite("id", &MHS::ENUCommand::id)
        .def_readwrite("data", &MHS::ENUCommand::data)
        ;
    pybind11::class_<MHS::PyENUData>(m, "ENUData")
        .def(pybind11::init<>())
        .def("json", [](const MHS::PyENUData& self) {
                pybind11::list l;
                for (const auto& x: self.temps)
                    l.append(x);
                using namespace pybind11::literals;
                return pybind11::dict(
                    "timestamp"_a = pybind11::cast(self.timestamp).attr("json")(),
                    "data"_a = l
                    );
            })
        .def_readwrite("timestamp", &MHS::PyENUData::timestamp)
        .def_readwrite("temps", &MHS::PyENUData::temps)
        ;
    pybind11::class_<MHS::ENUIPC>(m, "ENUIPC")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &MHS::ENUIPC::enqueue_command)
        .def("dequeue_command", &MHS::ENUIPC::dequeue_command)
        .def("ref_data", pybind11::overload_cast<>(&MHS::ENUIPC::ref_data), pybind11::return_value_policy::reference)
        .def("cref_data", pybind11::overload_cast<>(&MHS::ENUIPC::ref_data, pybind11::const_), pybind11::return_value_policy::reference)
        ;
}
