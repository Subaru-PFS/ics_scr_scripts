#include <string>
#include <cstdint>
#include "pybind11/pybind11.h"
#include "keys_34972a_34901a_ipc.hh"

PYBIND11_MODULE(keys_34972a_34901a_ipc, m)
{
    pybind11::module::import("std_array");
    pybind11::module::import("std_ctime");
    pybind11::enum_<KEYS::DAQCommandId>(m, "DAQCommandId")
        .value("TRIGGER", KEYS::DAQCommandId::TRIGGER)
        .export_values()
        ;
    pybind11::class_<KEYS::DAQCommand>(m, "DAQCommand")
        .def(pybind11::init<enum KEYS::DAQCommandId, std::int32_t>())
        .def_readwrite("id", &KEYS::DAQCommand::id)
        .def_readwrite("data", &KEYS::DAQCommand::data)
        ;
    pybind11::class_<KEYS::PyDAQData>(m, "DAQData")
        .def(pybind11::init<>())
        .def("json", [](const KEYS::PyDAQData& self) {
                pybind11::list l;
                for (const auto& x: self.readings)
                    l.append(x);
                using namespace pybind11::literals;
                return pybind11::dict(
                    "timestamp"_a = pybind11::cast(self.timestamp).attr("json")(),
                    "data"_a = l
                    );
            })
        .def_readwrite("timestamp", &KEYS::PyDAQData::timestamp)
        .def_readwrite("readings", &KEYS::PyDAQData::readings)
        ;
    pybind11::class_<KEYS::DAQIPC>(m, "DAQIPC")
        .def(pybind11::init<const std::string&>())
        .def("enqueue_command", &KEYS::DAQIPC::enqueue_command)
        .def("dequeue_command", &KEYS::DAQIPC::dequeue_command)
        .def("ref_data", pybind11::overload_cast<>(&KEYS::DAQIPC::ref_data), pybind11::return_value_policy::reference)
        .def("cref_data", pybind11::overload_cast<>(&KEYS::DAQIPC::ref_data, pybind11::const_), pybind11::return_value_policy::reference)
        ;
}
