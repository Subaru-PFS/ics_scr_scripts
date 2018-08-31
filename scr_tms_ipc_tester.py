#!/usr/bin/python3

import configparser
import argparse
import scr_tms_ipc


def main():
    '''Function to test C++ class SCR::TMSIPC from Python via pybind11'''
    parser = argparse.ArgumentParser(description='Test C++ class SCR::TMSIPC from Python via pybind11')
    parser.add_argument('-d', '--device', metavar='<device>', nargs=1, default=['tms'], help='device')
    parser.add_argument('attribute', metavar='<attribute>', nargs='?', default='', help='attribute')
    arguments = parser.parse_args()
    ipc = scr_tms_ipc.TMSIPC(arguments.device[0])
    if not arguments.attribute:
        print('timestamp=({},{})'.format(ipc.ref_data().timestamp.tv_sec, ipc.ref_data().timestamp.tv_nsec))
        print('process_temperature={}'.format(ipc.ref_data().process_temperature))
        print('temperature_weights={}'.format([x for x in ipc.ref_data().temperature_weights]))
    elif arguments.attribute.startswith('timestamp'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            timestamp = [int(x) for x in value.split(',')]
            ipc.ref_data().timestamp.tv_sec = timestamp[0]
            ipc.ref_data().timestamp.tv_nsec = timestamp[1]
        else:
            print('timestamp=({},{})'.format(ipc.ref_data().timestamp.tv_sec, ipc.ref_data().timestamp.tv_nsec))
    elif arguments.attribute.startswith('temperature_weights'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            weights = [float(x) for x in value.split(',')]
            for i in range(min(len(ipc.ref_data().temperature_weights), len(weights))):
                ipc.ref_data().temperature_weights[i] = weights[i]
        else:
            print('temperature_weights={}'.format([x for x in ipc.ref_data().temperature_weights]))
    elif arguments.attribute.startswith('set_weight'):
        attribute, values = arguments.attribute.split('=')
        pos, value = values.split(',')
        command = scr_tms_ipc.TMSCommand(scr_tms_ipc.TMSCommandId.SET_WEIGHT, int(pos), float(value))
        ipc.enqueue_command(command, 0)
    else:
        print(arguments.attribute, '=', getattr(ipc, arguments.attribute))


if __name__ == '__main__':
    main()
