#include <string>
#include <vector>
#include <cstdint>
#include "boost/noncopyable.hpp"
#include "boost/python.hpp"
#include "boost_python_type_converter.hh"
#include "smc_hrz.hh"

BOOST_PYTHON_MODULE(smc_hrz_boost)
{
    boost::python::to_python_converter<std::vector<std::uint16_t, std::allocator<std::uint16_t> >, vector_to_list<std::uint16_t> >();

    // For overload resolution
    void (SMC::HRZThermoChiller::*set_set_temperature)(std::int16_t) = &SMC::HRZThermoChiller::set_temperature;
    std::int16_t (SMC::HRZThermoChiller::*get_set_temperature)() = &SMC::HRZThermoChiller::set_temperature;
    void (SMC::HRZThermoChiller::*set_set_flow_rate)(std::int16_t) = &SMC::HRZThermoChiller::set_flow_rate;
    std::int16_t (SMC::HRZThermoChiller::*get_set_flow_rate)() = &SMC::HRZThermoChiller::set_flow_rate;

    boost::python::class_<SMC::HRZThermoChiller, boost::noncopyable>(
        "HRZThermoChiller", boost::python::init<const std::string&, const std::string&, std::uint8_t>())
        .add_property("discharge_temperature", &SMC::HRZThermoChiller::discharge_temperature)
        .add_property("discharge_flow_rate", &SMC::HRZThermoChiller::discharge_flow_rate)
        .add_property("discharge_pressure", &SMC::HRZThermoChiller::discharge_pressure)
        .add_property("electrical_resistance", &SMC::HRZThermoChiller::electrical_resistance)
        .add_property("status_flag", &SMC::HRZThermoChiller::status_flag)
        .add_property("alarm_flag_1", &SMC::HRZThermoChiller::alarm_flag_1)
        .add_property("alarm_flag_2", &SMC::HRZThermoChiller::alarm_flag_2)
        .add_property("set_temperature", get_set_temperature, set_set_temperature)
        .add_property("set_flow_rate", get_set_flow_rate, set_set_flow_rate)
        .add_property("run_state", &SMC::HRZThermoChiller::run_state)
        .def("run_start", &SMC::HRZThermoChiller::run_start)
        .def("run_stop", &SMC::HRZThermoChiller::run_stop)
        .add_property("auto_purge_state", &SMC::HRZThermoChiller::auto_purge_state)
        .def("auto_purge_start", &SMC::HRZThermoChiller::auto_purge_start)
        .def("auto_purge_stop", &SMC::HRZThermoChiller::auto_purge_stop)
        .def("read_registers", &SMC::HRZThermoChiller::read_registers)
        ;
}
