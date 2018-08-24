#!/usr/bin/python3

import configparser
import argparse
import mhs_enu_ipc


def main():
    '''Function to test C++ class MHS::ENUIPC from Python via pybind11'''
    parser = argparse.ArgumentParser(description='Test C++ class MHS::ENUIPC from Python via pybind11')
    parser.add_argument('--device', metavar='<device>', nargs=1, default=['enu1'], help='device')
    parser.add_argument('attribute', metavar='<attribute>', nargs=1, help='attribute')
    arguments = parser.parse_args()
    ipc = mhs_enu_ipc.ENUIPC(arguments.device[0])
    if arguments.attribute[0] == 'nop':
        command = mhs_enu_ipc.ENUCommand(mhs_enu_ipc.ENUCommandId.NOP, 0)
        ipc.enqueue_command(command, 0)
    elif arguments.attribute[0] == 'get':
        print('timestamp=({},{})'.format(ipc.ref_data().timestamp.tv_sec, ipc.ref_data().timestamp.tv_nsec))
        print('temps={}'.format([x for x in ipc.ref_data().temps]))
    elif arguments.attribute[0].startswith('timestamp'):
        if '=' in arguments.attribute[0]:
            attribute, value = arguments.attribute[0].split('=')
            timestamp = [int(x) for x in value.split(',')]
            ipc.ref_data().timestamp.tv_sec = timestamp[0]
            ipc.ref_data().timestamp.tv_nsec = timestamp[1]
        else:
            print('timestamp=({},{})'.format(ipc.ref_data().timestamp.tv_sec, ipc.ref_data().timestamp.tv_nsec))
    elif arguments.attribute[0].startswith('temps'):
        if '=' in arguments.attribute[0]:
            attribute, value = arguments.attribute[0].split('=')
            temps = [float(x) for x in value.split(',')]
            for i in range(min(len(ipc.ref_data().temps), len(temps))):
                ipc.ref_data().temps[i] = temps[i]
        else:
            print('temps={}'.format([x for x in ipc.ref_data().temps]))
    else:
        print(arguments.attribute[0], '=', getattr(ipc, arguments.attribute[0]))


if __name__ == '__main__':
    main()
