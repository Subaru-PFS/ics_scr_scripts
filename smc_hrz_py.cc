#include <string>
#include <cstdint>
#include "pybind11/pybind11.h"
#include "pybind11/stl.h"
#include "smc_hrz.hh"

PYBIND11_MODULE(smc_hrz, m)
{
    pybind11::class_<SMC::HRZThermoChiller>(m, "HRZThermoChiller")
        .def(pybind11::init<const std::string&, const std::string&, std::uint8_t>())
        .def_property_readonly("discharge_temperature", &SMC::HRZThermoChiller::discharge_temperature)
        .def_property_readonly("discharge_flow_rate", &SMC::HRZThermoChiller::discharge_flow_rate)
        .def_property_readonly("discharge_pressure", &SMC::HRZThermoChiller::discharge_pressure)
        .def_property_readonly("electrical_resistance", &SMC::HRZThermoChiller::electrical_resistance)
        .def_property_readonly("status_flag", &SMC::HRZThermoChiller::status_flag)
        .def_property_readonly("alarm_flag_1", &SMC::HRZThermoChiller::alarm_flag_1)
        .def_property_readonly("alarm_flag_2", &SMC::HRZThermoChiller::alarm_flag_2)
        .def_property(
            "set_temperature",
            pybind11::overload_cast<>(&SMC::HRZThermoChiller::set_temperature),
            pybind11::overload_cast<std::int16_t>(&SMC::HRZThermoChiller::set_temperature)
            )
        .def_property(
            "set_flow_rate",
            pybind11::overload_cast<>(&SMC::HRZThermoChiller::set_flow_rate),
            pybind11::overload_cast<std::int16_t>(&SMC::HRZThermoChiller::set_flow_rate)
            )
        .def_property_readonly("run_state", &SMC::HRZThermoChiller::run_state)
        .def("run_start", &SMC::HRZThermoChiller::run_start)
        .def("run_stop", &SMC::HRZThermoChiller::run_stop)
        .def_property_readonly("auto_purge_state", &SMC::HRZThermoChiller::auto_purge_state)
        .def("auto_purge_start", &SMC::HRZThermoChiller::auto_purge_start)
        .def("auto_purge_stop", &SMC::HRZThermoChiller::auto_purge_stop)
        .def("read_registers", &SMC::HRZThermoChiller::read_registers)
        ;
}
