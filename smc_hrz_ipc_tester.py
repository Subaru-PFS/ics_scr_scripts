#!/usr/bin/python3

import configparser
import argparse
import smc_hrz_ipc


def main():
    '''Function to test C++ class SMC::HRZIPC from Python via pybind11'''
    parser = argparse.ArgumentParser(description='Test C++ class SMC::HRZIPC from Python via pybind11')
    parser.add_argument('-v', '--verbose', action='store_true', help='verbose')
    parser.add_argument('-d', '--device', metavar='<device>', nargs=1, default=['smc1'], help='device')
    parser.add_argument('attribute', metavar='<attribute>', nargs='?', default='', help='attribute')
    arguments = parser.parse_args()
    ipc = smc_hrz_ipc.HRZIPC(arguments.device[0])
    if not arguments.attribute:
        if arguments.verbose:
            print('timestamp={},{}'.format(ipc.ref_data().timestamp.tv_sec, ipc.ref_data().timestamp.tv_nsec))
            print('circulating_fluid_discharging_temperature={}'.format(ipc.ref_data().registers[0]))
            print('circulating_fluid_discharging_flow_rate={}'.format(ipc.ref_data().registers[1]))
            print('circulating_fluid_discharging_pressure={}'.format(ipc.ref_data().registers[2]))
            print('circulating_fluid_electrical_resistance={}'.format(ipc.ref_data().registers[3]))
            print('status_flag={}'.format(ipc.ref_data().registers[4]))
            print('alarm_flag_1={}'.format(ipc.ref_data().registers[5]))
            print('alarm_flag_2={}'.format(ipc.ref_data().registers[6]))
            print('circulating_fluid_set_temperature={}'.format(ipc.ref_data().registers[11]))
            print('reserved={}'.format(ipc.ref_data().registers[12]))
            print('circulating_fluid_set_flow_rate={}'.format(ipc.ref_data().registers[13]))
        else:
            print('timestamp={},{}'.format(ipc.ref_data().timestamp.tv_sec, ipc.ref_data().timestamp.tv_nsec))
            print('registers={}'.format([x for x in ipc.ref_data().registers]))
    elif arguments.attribute.startswith('timestamp'):
        if '=' in arguments.attribute:
            attribute, values = arguments.attribute.split('=')
            tv_sec, tv_nsec = [int(x) for x in values.split(',')]
            ipc.ref_data().timestamp.tv_sec = tv_sec
            ipc.ref_data().timestamp.tv_nsec = tv_nsec
        else:
            print('timestamp={},{}'.format(ipc.ref_data().timestamp.tv_sec, ipc.ref_data().timestamp.tv_nsec))
    elif arguments.attribute.startswith('registers'):
        if '=' in arguments.attribute:
            attribute, values = arguments.attribute.split('=')
            registers = [int(x) for x in values.split(',')]
            for i in range(min(len(ipc.ref_data().registers), len(registers))):
                ipc.ref_data().registers[i] = registers[i]
        else:
            print('registers={}'.format([x for x in ipc.ref_data().registers]))
    elif arguments.attribute.startswith('set_temperature'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            command = smc_hrz_ipc.HRZCommand(smc_hrz_ipc.HRZCommandId.SET_TEMPERATURE, int(value))
            ipc.enqueue_command(command, 0)
        else:
            print('set_temperature={}'.format(ipc.ref_data().registers[11]))
    elif arguments.attribute.startswith('set_flow_rate'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            command = smc_hrz_ipc.HRZCommand(smc_hrz_ipc.HRZCommandId.SET_FLOW_RATE, int(value))
            ipc.enqueue_command(command, 0)
        else:
            print('set_flow_rate={}'.format(ipc.ref_data().registers[13]))
    elif arguments.attribute == 'run_start':
        command = smc_hrz_ipc.HRZCommand(smc_hrz_ipc.HRZCommandId.RUN_START, 0)
        ipc.enqueue_command(command, 0)
    elif arguments.attribute == 'run_stop':
        command = smc_hrz_ipc.HRZCommand(smc_hrz_ipc.HRZCommandId.RUN_STOP, 0)
        ipc.enqueue_command(command, 0)
    else:
        print(arguments.attribute, '=', getattr(ipc, arguments.attribute))


if __name__ == '__main__':
    main()
