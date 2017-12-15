#!/usr/bin/python3

import configparser
import argparse
import smc_hrz_ipc


def main():
    '''Function to test C++ class SMC::HRZIPC from Python via pybind11'''
    parser = argparse.ArgumentParser(description='Test C++ class SMC::HRZIPC from Python via pybind11')
    parser.add_argument('--device', metavar='<device>', nargs=1, default='smc1', help='device')
    parser.add_argument('attribute', metavar='<attribute>', nargs=1, help='attribute')
    arguments = parser.parse_args()
    ipc = smc_hrz_ipc.HRZIPC(arguments.device[0])
    if arguments.attribute[0] == 'run_start':
        command = smc_hrz_ipc.HRZCommand(smc_hrz_ipc.HRZCommandId.RUN_START, 0)
        ipc.enqueue_command(command, 0)
    elif arguments.attribute[0] == 'run_stop':
        command = smc_hrz_ipc.HRZCommand(smc_hrz_ipc.HRZCommandId.RUN_STOP, 0)
        ipc.enqueue_command(command, 0)
    elif arguments.attribute[0] == 'read_registers':
        data = ipc.copy_data()
        print('circulating fluid discharging temperature =', data.registers[0])
        print('circulating fluid discharging flow rate =', data.registers[1])
        print('circulating fluid discharging pressure =', data.registers[2])
        print('circulating fluid electrical resistance =', data.registers[3])
        print('status flag =', data.registers[4])
        print('alarm flag 1 =', data.registers[5])
        print('alarm flag 2 =', data.registers[6])
        print('circulating fluid set temperature =', data.registers[11])
        print('reserved =', data.registers[12])
        print('circulating fluid set flow rate =', data.registers[13])
    elif arguments.attribute[0].startswith('set_temperature'):
        if '=' in arguments.attribute[0]:
            attribute, value = arguments.attribute[0].split('=')
            command = smc_hrz_ipc.HRZCommand(smc_hrz_ipc.HRZCommandId.SET_TEMPERATURE, int(value))
            ipc.enqueue_command(command, 0)
        else:
            data = ipc.copy_data()
            print('set_temperature =', data.registers[11])
    elif arguments.attribute[0].startswith('set_flow_rate'):
        if '=' in arguments.attribute[0]:
            attribute, value = arguments.attribute[0].split('=')
            command = smc_hrz_ipc.HRZCommand(smc_hrz_ipc.HRZCommandId.SET_FLOW_RATE, int(value))
            ipc.enqueue_command(command, 0)
        else:
            data = ipc.copy_data()
            print('set_flow_rate =', data.registers[13])
    else:
        print(arguments.attribute[0], '=', getattr(ipc, arguments.attribute[0]))


if __name__ == '__main__':
    main()
