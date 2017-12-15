#!/usr/bin/python3

import configparser
import argparse
import smc_hrz_boost


def main():
    '''Function to test C++ class SMC::HRZThermoChiller from Python via Boost.Python'''
    parser = configparser.SafeConfigParser()
    parser.read('system.ini')
    chiller = smc_hrz_boost.HRZThermoChiller(parser.get('smc1', 'address'), parser.get('smc1', 'port'), parser.getint('smc1', 'slave'))
    parser = argparse.ArgumentParser(description='Test C++ class SMC::HRZThermoChiller from Python via Boost.Python')
    parser.add_argument('attribute', metavar='<attribute>', nargs=1, help='attribute to show or modify')
    arguments = parser.parse_args()
    if arguments.attribute[0] == 'run_start':
        chiller.run_start()
    elif arguments.attribute[0] == 'run_stop':
        chiller.run_stop()
    elif arguments.attribute[0] == 'auto_purge_start':
        chiller.auto_purge_start()
    elif arguments.attribute[0] == 'auto_purge_stop':
        chiller.auto_purge_stop()
    elif arguments.attribute[0] == 'read_registers':
        registers = chiller.read_registers(0x0000, 16)
        print('circulating fluid discharging temperature =', registers[0])
        print('circulating fluid discharging flow rate =', registers[1])
        print('circulating fluid discharging pressure =', registers[2])
        print('circulating fluid electrical resistance =', registers[3])
        print('status flag =', registers[4])
        print('alarm flag 1 =', registers[5])
        print('alarm flag 2 =', registers[6])
        print('circulating fluid set temperature =', registers[11])
        print('reserved =', registers[12])
        print('circulating fluid set flow rate =', registers[13])
    elif arguments.attribute[0].startswith('set_temperature'):
        if '=' in arguments.attribute[0]:
            attribute, value = arguments.attribute[0].split('=')
            chiller.set_temperature = int(value)
        else:
            print('set_temperature =', chiller.set_temperature)
    elif arguments.attribute[0].startswith('set_flow_rate'):
        if '=' in arguments.attribute[0]:
            attribute, value = arguments.attribute[0].split('=')
            chiller.set_flow_rate = int(value)
        else:
            print('set_flow_rate =', chiller.set_flow_rate)
    else:
        print(arguments.attribute[0], '=', getattr(chiller, arguments.attribute[0]))


if __name__ == '__main__':
    main()
