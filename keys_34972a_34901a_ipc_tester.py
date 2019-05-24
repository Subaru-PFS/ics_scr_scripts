#!/usr/bin/python3

import configparser
import argparse
import keys_34972a_34901a_ipc


def main():
    '''Function to test C++ class KEYS::DAQIPC from Python via pybind11'''
    parser = argparse.ArgumentParser(description='Test C++ class KEYS::DAQIPC from Python via pybind11')
    parser.add_argument('-d', '--device', metavar='<device>', nargs=1, default=['keys1'], help='device')
    parser.add_argument('attribute', metavar='<attribute>', nargs='?', default='', help='attribute')
    arguments = parser.parse_args()
    ipc = keys_34972a_34901a_ipc.DAQIPC(arguments.device[0])
    if not arguments.attribute:
        print('timestamp={},{}'.format(ipc.ref_data().timestamp.tv_sec, ipc.ref_data().timestamp.tv_nsec))
        print('readings={}'.format([x for x in ipc.ref_data().readings]))
    elif arguments.attribute.startswith('timestamp'):
        if '=' in arguments.attribute:
            attribute, values = arguments.attribute.split('=')
            tv_sec, tv_nsec = [int(x) for x in values.split(',')]
            ipc.ref_data().timestamp.tv_sec = tv_sec
            ipc.ref_data().timestamp.tv_nsec = tv_nsec
        else:
            print('timestamp={},{}'.format(ipc.ref_data().timestamp.tv_sec, ipc.ref_data().timestamp.tv_nsec))
    elif arguments.attribute.startswith('readings'):
        if '=' in arguments.attribute:
            attribute, values = arguments.attribute.split('=')
            readings = [float(x) for x in values.split(',')]
            for i in range(min(len(ipc.ref_data().readings), len(readings))):
                ipc.ref_data().readings[i] = readings[i]
        else:
            print('readings={}'.format([x for x in ipc.ref_data().readings]))
    elif arguments.attribute == 'trigger':
        command = keys_34972a_34901a_ipc.DAQCommand(keys_34972a_34901a_ipc.DAQCommandId.TRIGGER, 0)
        ipc.enqueue_command(command, 0)
    else:
        print(arguments.attribute, '=', getattr(ipc, arguments.attribute))


if __name__ == '__main__':
    main()
