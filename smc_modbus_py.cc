#include <string>
#include "pybind11/pybind11.h"
#include "smc_modbus.hh"

PYBIND11_MODULE(smc_modbus, m)
{
    pybind11::class_<SMC::MODBUS>(m, "MODBUS")
        .def(pybind11::init<const std::string&, const std::string&>())
        .def("read_register", &SMC::MODBUS::read_register)
        .def("read_registers", &SMC::MODBUS::read_registers)
        .def("write_register", &SMC::MODBUS::write_register)
        .def("write_registers", &SMC::MODBUS::write_registers)
        .def("read_write_registers", &SMC::MODBUS::read_write_registers)
        ;
}
