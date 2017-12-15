#include <string>
#include "boost/noncopyable.hpp"
#include "boost/python.hpp"
#include "smc_modbus.hh"

BOOST_PYTHON_MODULE(smc_modbus_boost)
{
    boost::python::class_<SMC::MODBUS, boost::noncopyable>(
        "MODBUS", boost::python::init<const std::string&, const std::string&>())
        .def("read_register", &SMC::MODBUS::read_register)
        .def("read_registers", &SMC::MODBUS::read_registers)
        .def("write_register", &SMC::MODBUS::write_register)
        .def("write_registers", &SMC::MODBUS::write_registers)
        .def("read_write_registers", &SMC::MODBUS::read_write_registers)
        ;
}
