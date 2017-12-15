#include <string>
#include <vector>
#include <cstdint>

#include "smc_exception.hh"
#include "smc_modbus_master.hh"

namespace SMC
{

std::string
MODBUSm::encode_rtu_(std::vector<std::uint8_t> /*copy*/ rtu)
{
    rtu.push_back(lrc_(&rtu[0], &rtu[rtu.size()]));     // Append LRC
    std::string message(1 /*:*/ + 2 * rtu.size() + 2 /*CR+LF*/, ' ');
    std::string::size_type p = 0;
    message[p++] = ':';
    for (const std::uint8_t& byte: rtu)
    {
        message[p++] = hex2asc_(byte >> 4);
        message[p++] = hex2asc_(byte & 0xf);
    }
    message[p++] = '\r';
    message[p++] = '\n';
    return message;
}

std::vector<std::uint8_t>
MODBUSm::decode_rtu_(const std::string& message)
{
    if (message.size() < 1 /*:*/ + 2 /*slave*/ + 2 /*function*/ + 2 /*LRC*/ + 2 /*CR+LF*/
        || message[0] != ':'
        || message[message.size() - 2] != '\r'
        || message[message.size() - 1] != '\n')
        throw Exception("MODBUSm::decode_rtu_: Invalid message format");
    std::vector<std::uint8_t>::size_type size
        = message.size() - (1 /*:*/ + 2 /*CR+LF*/);
    if (size % 2)
        throw Exception("MODBUSm::decode_rtu_: Invalid message size");
    size >>= 1; // nibbles -> bytes
    std::vector<std::uint8_t> rtu(size, 0x0);
    std::string::size_type p = 1;
    for (std::uint8_t& byte: rtu)
    {
        byte = asc2hex_(message[p++]) << 4;
        byte += asc2hex_(message[p++]);
    }
    if (lrc_(&rtu[0], &rtu[rtu.size() - 1]) != rtu[rtu.size() - 1] /*LRC*/)
        throw Exception("MODBUSm::decode_rtu_: Checksum error");
    rtu.pop_back();     // Remove LRC
    return rtu;
}

}       // namespace SMC
