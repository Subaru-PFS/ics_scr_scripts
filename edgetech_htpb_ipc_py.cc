#include <string>
#include <cstdint>
#include "pybind11/pybind11.h"
#include "edgetech_htpb_ipc.hh"

PYBIND11_MODULE(edgetech_htpb_ipc, m)
{
    pybind11::module::import("std_array");
    pybind11::module::import("std_ctime");
    pybind11::enum_<Edgetech::HTPBCommandId>(m, "HTPBCommandId")
        .value("MEASURE", Edgetech::HTPBCommandId::MEASURE)
        .export_values()
        ;
    pybind11::class_<Edgetech::HTPBCommand>(m, "HTPBCommand")
        .def(pybind11::init<enum Edgetech::HTPBCommandId, std::int32_t>())
        .def_readwrite("id", &Edgetech::HTPBCommand::id)
        .def_readwrite("data", &Edgetech::HTPBCommand::data)
        ;
    pybind11::class_<Edgetech::PyHTPBData>(m, "HTPBData")
        .def(pybind11::init<>())
        .def("json", [](const Edgetech::PyHTPBData& self) {
                pybind11::list l;
                for (const auto& x: self.readings)
                    l.append(x);
                using namespace pybind11::literals;
                return pybind11::dict(
                    "timestamp"_a = pybind11::cast(self.timestamp).attr("json")(),
                    "data"_a = l
                    );
            })
        .def_readwrite("timestamp", &Edgetech::PyHTPBData::timestamp)
        .def_readwrite("readings", &Edgetech::PyHTPBData::readings)
        ;
    pybind11::class_<Edgetech::HTPBIPC>(m, "HTPBIPC")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &Edgetech::HTPBIPC::enqueue_command)
        .def("dequeue_command", &Edgetech::HTPBIPC::dequeue_command)
        .def("ref_data", pybind11::overload_cast<>(&Edgetech::HTPBIPC::ref_data), pybind11::return_value_policy::reference)
        .def("cref_data", pybind11::overload_cast<>(&Edgetech::HTPBIPC::ref_data, pybind11::const_), pybind11::return_value_policy::reference)
        ;
}
