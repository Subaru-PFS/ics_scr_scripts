#include <string>
#include <vector>
#include <cstdint>
#include "boost/noncopyable.hpp"
#include "boost/python.hpp"
#include "boost_python_type_converter.hh"
#include "smc_hrs.hh"

BOOST_PYTHON_MODULE(smc_hrs_boost)
{
    boost::python::to_python_converter<std::vector<std::uint16_t, std::allocator<std::uint16_t> >, vector_to_list<std::uint16_t> >();

    // For overload resolution
    void (SMC::HRSThermoChiller::*set_set_temperature)(std::int16_t) = &SMC::HRSThermoChiller::set_temperature;
    std::int16_t (SMC::HRSThermoChiller::*get_set_temperature)() = &SMC::HRSThermoChiller::set_temperature;

    boost::python::class_<SMC::HRSThermoChiller, boost::noncopyable>(
        "HRSThermoChiller", boost::python::init<const std::string&, const std::string&, std::uint8_t>())
        .add_property("discharge_temperature", &SMC::HRSThermoChiller::discharge_temperature)
        .add_property("discharge_pressure", &SMC::HRSThermoChiller::discharge_pressure)
        .add_property("electrical_resistivity", &SMC::HRSThermoChiller::electrical_resistivity)
        .add_property("status_flag_1", &SMC::HRSThermoChiller::status_flag_1)
        .add_property("status_flag_2", &SMC::HRSThermoChiller::status_flag_2)
        .add_property("alarm_flag_1", &SMC::HRSThermoChiller::alarm_flag_1)
        .add_property("alarm_flag_2", &SMC::HRSThermoChiller::alarm_flag_2)
        .add_property("alarm_flag_3", &SMC::HRSThermoChiller::alarm_flag_3)
        .add_property("set_temperature", get_set_temperature, set_set_temperature)
        .add_property("run_state", &SMC::HRSThermoChiller::run_state)
        .def("run_start", &SMC::HRSThermoChiller::run_start)
        .def("run_stop", &SMC::HRSThermoChiller::run_stop)
        .def("read_registers", &SMC::HRSThermoChiller::read_registers)
        ;
}
