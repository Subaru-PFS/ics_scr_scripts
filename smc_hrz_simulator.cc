#include <iostream>
#include <memory>
#include <stdexcept>
#include <string>
#include <thread>
#include <utility>
#include <vector>
#include <cstdint>
#include "socket_exception.hh"
#include "socket.hh"
#include "command_line.hh"
#include "ini_parser.hh"
#include "smc_hrz_ipc.hh"
#include "smc_exception.hh"
#include "smc_modbus_master.hh"

class SMCsim
{
public:
    explicit SMCsim(const std::string& device);
    //SMCsim(const SMCsim&);
    //SMCsim& operator=(const SMCsim&);
    //SMCsim(SMCsim&&);
    //SMCsim& operator=(SMCsim&&);
    //~SMCsim();
    std::uint16_t read(std::uint16_t addr) const;
    void write(std::uint16_t addr, std::uint16_t data);
private:
    mutable SMC::HRZIPC ipc_;
};

inline
SMCsim::SMCsim(const std::string& device)
    : ipc_("sim_" + device)
{
    ipc_.ref_data().registers[0x0004] = 0x0020;      // Remote flag
}

inline std::uint16_t
SMCsim::read(std::uint16_t addr) const
{
    if (addr > 0x000f)
        throw std::out_of_range("Address out of range");
    return ipc_.ref_data().registers[addr];
}

inline void
SMCsim::write(std::uint16_t addr, std::uint16_t data)
{
    if (addr > 0x000f)
        throw std::out_of_range("Address out of range");
    ipc_.ref_data().registers[addr] = data;
    if (addr == 0x000c)
    {
        // Copy run command bit to run state bit
        if (data & 0x0001)
            ipc_.ref_data().registers[0x0004] |= 0x0001;
        else
            ipc_.ref_data().registers[0x0004] &= 0xfffe;
    }
}

void
server(std::unique_ptr<net::socket<net::TCPIPv6> >&& s, const std::string& device, std::uint8_t slave)
{
    try
    {
        SMCsim sim(device);
        SMC::MODBUSm m(std::move(s));
        for (;;)
            try
            {
                const std::vector<std::uint8_t> rtu = m.recv();
                // If an exception was not thrown, the size of rtu is at least 2:
                //     rtu[0]: slave
                //     rtu[1]: function code (0x03, 0x06, 0x10, or 0x17)
                if (rtu[0] != slave)
                    continue;
                else if (rtu[1] == 0x03)
                {
                    if (rtu.size() != 6)
                    {
                        m.send({ rtu[0], rtu[1] | 0x80, 0x03 });
                        continue;
                    }
                    const std::uint16_t addr = rtu[2] << 8 | rtu[3];
                    const std::uint16_t qty = rtu[4] << 8 | rtu[5];
                    if (addr > 0x000f || addr + qty > 16)
                    {
                        m.send({ rtu[0], rtu[1] | 0x80, 0x02 });
                        continue;
                    }
                    std::vector<std::uint8_t> rtu_r(3 + (qty << 1), 0x00);
                    rtu_r[0] = rtu[0];
                    rtu_r[1] = rtu[1];
                    rtu_r[2] = qty << 1;  // byte count
                    std::vector<std::uint8_t>::size_type p = 3;
                    for (std::vector<std::uint8_t>::size_type q = addr; q != addr + qty; ++q)
                    {
                        const std::uint16_t word = sim.read(q);
                        rtu_r[p++] = word >> 8;
                        rtu_r[p++] = word & 0xff;
                    }
                    m.send(rtu_r);
                }
                else if (rtu[1] == 0x06)
                {
                    if (rtu.size() != 6)
                    {
                        m.send({ rtu[0], rtu[1] | 0x80, 0x03 });
                        continue;
                    }
                    const std::uint16_t addr = rtu[2] << 8 | rtu[3];
                    const std::uint16_t data = rtu[4] << 8 | rtu[5];
                    if (addr > 0x000f)
                    {
                        m.send({ rtu[0], rtu[1] | 0x80, 0x02 });
                        continue;
                    }
                    sim.write(addr, data);
                    // Response message == request message
                    m.send(rtu);
                }
                else if (rtu[1] == 0x10)
                {
                    if (rtu.size() < 7)
                    {
                        m.send({ rtu[0], rtu[1] | 0x80, 0x03 });
                        continue;
                    }
                    const std::uint16_t addr = rtu[2] << 8 | rtu[3];
                    const std::uint16_t qty = rtu[4] << 8 | rtu[5];
                    if (addr > 0x000f || addr + qty > 16)
                    {
                        m.send({ rtu[0], rtu[1] | 0x80, 0x02 });
                        continue;
                    }
                    if (rtu.size() != 7 + (qty << 1))
                    {
                        m.send({ rtu[0], rtu[1] | 0x80, 0x03 });
                        continue;
                    }
                    if (rtu[6] != qty << 1)
                    {
                        m.send({ rtu[0], rtu[1] | 0x80, 0x03 });
                        continue;
                    }
                    std::vector<std::uint8_t>::size_type p = 7;
                    for (std::vector<std::uint8_t>::size_type q = addr; q != addr + qty; ++q)
                    {
                        std::uint16_t word = rtu[p++] << 8;
                        word += rtu[p++];
                        sim.write(q, word);
                    }
                    // Response message == first 6 bytes of request message
                    m.send(std::vector<std::uint8_t>(&rtu[0], &rtu[6]));
                }
                else if (rtu[1] == 0x17)
                {
                    if (rtu.size() < 11)
                    {
                        m.send({ rtu[0], rtu[1] | 0x80, 0x03 });
                        continue;
                    }
                    const std::uint16_t rd_addr = rtu[2] << 8 | rtu[3];
                    const std::uint16_t rd_qty = rtu[4] << 8 | rtu[5];
                    const std::uint16_t wr_addr = rtu[6] << 8 | rtu[7];
                    const std::uint16_t wr_qty = rtu[8] << 8 | rtu[9];
                    if (rd_addr > 0x000f || rd_addr + rd_qty > 16
                        || wr_addr > 0x000f || wr_addr + wr_qty > 16)
                    {
std::cerr << "rd_addr = " << rd_addr << ", rd_qty = " << rd_qty << ", wr_addr = " << wr_addr << ", wr_qty = " << wr_qty << std::endl;
                        m.send({ rtu[0], rtu[1] | 0x80, 0x02 });
                        continue;
                    }
                    if (rtu.size() != 11 + (wr_qty << 1))
                    {
                        m.send({ rtu[0], rtu[1] | 0x80, 0x03 });
                        continue;
                    }
                    if (rtu[10] != wr_qty << 1)
                    {
                        m.send({ rtu[0], rtu[1] | 0x80, 0x03 });
                        continue;
                    }
                    std::vector<std::uint8_t>::size_type p = 11;
                    for (std::vector<std::uint8_t>::size_type q = wr_addr; q != wr_addr + wr_qty; ++q)
                    {
                        std::uint16_t word = rtu[p++] << 8;
                        word += rtu[p++];
                        sim.write(q, word);
                    }
                    std::vector<std::uint8_t> rtu_r(3 + (rd_qty << 1), 0x00);
                    rtu_r[0] = rtu[0];
                    rtu_r[1] = rtu[1];
                    rtu_r[2] = rd_qty << 1;  // byte count
                    p = 3;
                    for (std::vector<std::uint8_t>::size_type q = rd_addr; q != rd_addr + rd_qty; ++q)
                    {
                        const std::uint16_t word = sim.read(q);
                        rtu_r[p++] = word >> 8;
                        rtu_r[p++] = word & 0xff;
                    }
                    m.send(rtu_r);
                }
                else
                    m.send({ rtu[0], rtu[1] | 0x80, 0x01 });
            }
            catch (const SMC::Exception& e)
            {
                std::cerr << e.what() << std::endl;
            }
    }
    catch (const SMC::Exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    catch (const net::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
}

int
main(int argc, char** argv)
{
    CommandLine cl(argc, argv);
    try
    {
        // System configuration
        std::unique_ptr<IniParser> ini(
            new IniParser(cl.get("--configuration", "system.ini")));
        const auto device = cl.get("--device", "smc1");
        const auto port = cl.get("--port", ini->get<std::string>(device, "port"));
        const auto slave = cl.get("--slave", ini->get<std::uint8_t>(device, "slave"));
        // System configuration file is no longer needed
        ini.reset();
        net::socket_address<net::TCPIPv6> a(("0.0.0.0:" + port).c_str(), AI_PASSIVE);
        net::socket<net::TCPIPv6> s0;
        const int f = 1;
        s0.setsockopt(SOL_SOCKET, SO_REUSEADDR, &f, sizeof (f));
        s0.bind(a);
        s0.listen(1);
        for (;;)
        {
            std::unique_ptr<net::socket<net::TCPIPv6> > s(
                new net::socket<net::TCPIPv6>(s0.accept()));
            s->setsockopt(SOL_SOCKET, SO_KEEPALIVE, &f, sizeof (f));
            std::thread t(server, std::move(s), std::ref(device), slave);
            t.detach();
        }
    }
    catch (const net::exception& e)
    {
        std::cerr << e.what() << std::endl;
    }
    return 0;
}
