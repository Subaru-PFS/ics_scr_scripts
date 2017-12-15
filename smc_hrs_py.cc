#include <string>
#include <cstdint>
#include "pybind11/pybind11.h"
#include "pybind11/stl.h"
#include "smc_hrs.hh"

PYBIND11_MODULE(smc_hrs, m)
{
    pybind11::class_<SMC::HRSThermoChiller>(m, "HRSThermoChiller")
        .def(pybind11::init<const std::string&, const std::string&, std::uint8_t>())
        .def_property_readonly("discharge_temperature", &SMC::HRSThermoChiller::discharge_temperature)
        .def_property_readonly("discharge_pressure", &SMC::HRSThermoChiller::discharge_pressure)
        .def_property_readonly("electrical_resistivity", &SMC::HRSThermoChiller::electrical_resistivity)
        .def_property_readonly("status_flag_1", &SMC::HRSThermoChiller::status_flag_1)
        .def_property_readonly("status_flag_2", &SMC::HRSThermoChiller::status_flag_2)
        .def_property_readonly("alarm_flag_1", &SMC::HRSThermoChiller::alarm_flag_1)
        .def_property_readonly("alarm_flag_2", &SMC::HRSThermoChiller::alarm_flag_2)
        .def_property_readonly("alarm_flag_3", &SMC::HRSThermoChiller::alarm_flag_3)
        .def_property(
            "set_temperature",
            pybind11::overload_cast<>(&SMC::HRSThermoChiller::set_temperature),
            pybind11::overload_cast<std::int16_t>(&SMC::HRSThermoChiller::set_temperature)
            )
        .def_property_readonly("run_state", &SMC::HRSThermoChiller::run_state)
        .def("run_start", &SMC::HRSThermoChiller::run_start)
        .def("run_stop", &SMC::HRSThermoChiller::run_stop)
        .def("read_registers", &SMC::HRSThermoChiller::read_registers)
        ;
}
