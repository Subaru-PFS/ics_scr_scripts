#include <string>
#include <vector>
#include <cstdint>
#include "smc_exception.hh"
#include "smc_modbus.hh"

namespace SMC
{

// read from multiple registers
std::vector<std::uint16_t>
MODBUS::read_registers(
    std::uint8_t slave,
    std::uint16_t address,
    std::vector<std::uint16_t>::size_type quantity)
{
    std::vector<std::uint8_t> srtu(
        1 /*slave*/ + 1 /*function*/ + 2 /*address*/ + 2 /*quantity*/ + 1 /*LRC*/);
    srtu[0] = slave;
    srtu[1] = 0x3;
    srtu[2] = address >> 8;
    srtu[3] = address & 0xff;
    srtu[4] = quantity >> 8;
    srtu[5] = quantity & 0xff;
    srtu[6] = lrc_(&srtu[0], &srtu[6]);
    send_(srtu);

    const std::vector<std::uint8_t> srtu_r = recv_();
    if (srtu_r.size() != 1 /*slave*/ + 1 /*function*/ + 1 /*byte_count*/ + (quantity << 1) + 1 /*LRC*/)
        throw Exception("MODBUS::read_registers: Wrong RTU size " + std::to_string(srtu_r.size()));
    const std::uint8_t slave_r = srtu_r[0];
    if (slave_r != slave)
        throw Exception("MODBUS::read_registers: Slave address mismatch " + std::to_string(slave_r));
    const std::uint8_t function_r = srtu_r[1];
    if (function_r != 0x3)
        throw Exception("MODBUS::read_registers: Function code mismatch " + std::to_string(function_r));
    std::uint16_t quantity_r = srtu_r[2];       // bytes
    if (quantity_r % 2)
        throw Exception("MODBUS::read_registers: Odd byte count " + std::to_string(quantity_r));
    quantity_r >>= 1;   // bytes -> words
    if (quantity_r != quantity)
        throw Exception("MODBUS::read_registers: Quantity mismatch " + std::to_string(quantity_r));
    std::vector<std::uint16_t> data_r(quantity_r);
    std::vector<std::uint8_t>::size_type p = 3;
    for (std::uint16_t& word: data_r)
    {
        word = srtu_r[p++] << 8;
        word += srtu_r[p++];
    }
    return data_r;
}

// write to multiple registers
void
MODBUS::write_registers(
    std::uint8_t slave,
    std::uint16_t address,
    const std::vector<std::uint16_t>& data)
{
    std::vector<std::uint8_t> srtu(
        1 /*slave*/ + 1 /*function*/ + 2 /*address*/ + 2 /*quantity*/ + 1 /*byte_count*/ + (data.size() << 1) + 1 /*LRC*/);
    srtu[0] = slave;
    srtu[1] = 0x10;
    srtu[2] = address >> 8;
    srtu[3] = address & 0xff;
    srtu[4] = data.size() >> 8;
    srtu[5] = data.size() & 0xff;
    srtu[6] = data.size() << 1; // words -> bytes
    std::vector<std::uint8_t>::size_type p = 7;
    for (const std::uint16_t& word: data)
    {
        srtu[p++] = word >> 8;
        srtu[p++] = word & 0xff;
    }
    srtu[p] = lrc_(&srtu[0], &srtu[p]);
    send_(srtu);

    const std::vector<std::uint8_t> srtu_r = recv_();
    if (srtu_r.size() != 1 /*slave*/ + 1 /*function*/ + 2 /*address*/ + 2 /*quantity*/ + 1 /*LRC*/)
        throw Exception("MODBUS::write_registers: Wrong RTU size");
    const std::uint8_t slave_r = srtu_r[0];
    if (slave_r != slave)
        throw Exception("MODBUS::write_registers: Slave address mismatch " + std::to_string(slave_r));
    const std::uint8_t function_r = srtu_r[1];
    if (function_r != 0x10)
        throw Exception("MODBUS::write_registers: Function code mismatch " + std::to_string(function_r));
    const std::uint16_t address_r = (srtu_r[2] << 8) + srtu_r[3];
    if (address_r != address)
        throw Exception("MODBUS::write_registers: Address mismatch " + std::to_string(address_r));
    const std::uint16_t quantity_r = (srtu_r[4] << 8) + srtu_r[5];
    if (quantity_r != data.size())
        throw Exception("MODBUS::write_registers: Quantity mismatch " + std::to_string(quantity_r));
}

// write to multiple registers and read from multiple registers
std::vector<std::uint16_t>
MODBUS::read_write_registers(
    std::uint8_t slave,
    std::uint16_t read_address,
    std::vector<std::uint16_t>::size_type read_quantity,
    std::uint16_t address,
    const std::vector<std::uint16_t>& data)
{
    std::vector<std::uint8_t> srtu(
        1 /*slave*/ + 1 /*function*/ + 2 /*read_address*/ + 2 /*read_quantity*/ + 2 /*address*/ + 2 /*quantity*/ + 1 /*byte_count*/ + (data.size() << 1) + 1 /*LRC*/);
    srtu[0] = slave;
    srtu[1] = 0x17;
    srtu[2] = read_address >> 8;
    srtu[3] = read_address & 0xff;
    srtu[4] = read_quantity >> 8;
    srtu[5] = read_quantity & 0xff;
    srtu[6] = address >> 8;
    srtu[7] = address & 0xff;
    srtu[8] = data.size() >> 8;
    srtu[9] = data.size() & 0xff;
    srtu[10] = data.size() << 1; // words -> bytes
    std::vector<std::uint8_t>::size_type p = 11;
    for (const std::uint16_t& word: data)
    {
        srtu[p++] = word >> 8;
        srtu[p++] = word & 0xff;
    }
    srtu[p] = lrc_(&srtu[0], &srtu[p]);
    send_(srtu);

    const std::vector<std::uint8_t> srtu_r = recv_();
    if (srtu_r.size() != 1 /*slave*/ + 1 /*function*/ + 1 /*byte_count*/ + (read_quantity << 1) + 1 /*LRC*/)
        throw Exception("MODBUS::read_write_registers: Wrong RTU size " + std::to_string(srtu_r.size()));
    const std::uint8_t slave_r = srtu_r[0];
    if (slave_r != slave)
        throw Exception("MODBUS::read_write_registers: Slave address mismatch " + std::to_string(slave_r));
    const std::uint8_t function_r = srtu_r[1];
    if (function_r != 0x17)
        throw Exception("MODBUS::read_write_registers: Function code mismatch " + std::to_string(function_r));
    std::uint16_t quantity_r = srtu_r[2];       // bytes
    if (quantity_r % 2)
        throw Exception("MODBUS::read_write_registers: Odd byte count " + std::to_string(quantity_r));
    quantity_r >>= 1;   // bytes -> words
    if (quantity_r != read_quantity)
        throw Exception("MODBUS::read_write_registers: Quantity mismatch " + std::to_string(quantity_r));
    std::vector<std::uint16_t> data_r(quantity_r);
    std::vector<std::uint8_t>::size_type q = 3;
    for (std::uint16_t& word: data_r)
    {
        word = srtu_r[q++] << 8;
        word += srtu_r[q++];
    }
    return data_r;
}

std::string
MODBUS::encode_srtu_(const std::vector<std::uint8_t>& srtu)
{
    std::string message(1 /*:*/ + 2 * srtu.size() + 2 /*CR+LF*/, ' ');
    std::string::size_type p = 0;
    message[p++] = ':';
    for (const std::uint8_t& byte: srtu)
    {
        message[p++] = hex2asc_(byte >> 4);
        message[p++] = hex2asc_(byte & 0xf);
    }
    message[p++] = '\r';
    message[p++] = '\n';
    return message;
}

std::vector<std::uint8_t>
MODBUS::decode_srtu_(const std::string& message)
{
    if (message.size() < 1 /*:*/ + 2 /*slave*/ + 2 /*function*/ + 2 /*LRC*/ + 2 /*CR+LF*/
        || message[0] != ':'
        || message[message.size() - 2] != '\r'
        || message[message.size() - 1] != '\n')
        throw Exception("MODBUS::decode_srtu_: Invalid message format");
    std::vector<std::uint8_t>::size_type size
        = message.size() - (1 /*:*/ + 2 /*CR+LF*/);
    if (size % 2)
        throw Exception("MODBUS::decode_srtu_: Invalid message size");
    size >>= 1; // nibbles -> bytes
    std::vector<std::uint8_t> srtu(size, 0x0);
    std::string::size_type p = 1;
    for (std::uint8_t& byte: srtu)
    {
        byte = asc2hex_(message[p++]) << 4;
        byte += asc2hex_(message[p++]);
    }
    if (lrc_(&srtu[0], &srtu[srtu.size() - 1]) != srtu[srtu.size() - 1] /*LRC*/)
        throw Exception("MODBUS::decode_srtu_: Checksum error");
    if (srtu[1] /*function*/ & 0x80)
    {
        // Negative response
        if (srtu.size() != 1 /*slave*/ + 1 /*function*/ + 1 /*error*/ + 1 /*LRC*/)
            throw Exception("MODBUS::decode_srtu_: Negative response, wrong RTU size " + std::to_string(srtu.size()));
        throw Exception("MODBUS::decode_srtu_: Negative response, error " + std::to_string(srtu[2]));
    }
    return srtu;
}

}       // namespace SMC
