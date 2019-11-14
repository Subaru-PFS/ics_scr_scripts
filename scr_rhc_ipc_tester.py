#!/usr/bin/python3

import configparser
import argparse
import scr_rhc_ipc


def main():
    '''Function to test C++ class SCR::RHCIPC from Python via pybind11'''
    parser = argparse.ArgumentParser(description='Test C++ class SCR::RHCIPC from Python via pybind11')
    parser.add_argument('-d', '--device', metavar='<device>', nargs=1, default=['rhc'], help='device')
    parser.add_argument('attribute', metavar='<attribute>', nargs='?', default='', help='attribute')
    arguments = parser.parse_args()
    ipc = scr_rhc_ipc.RHCIPC(arguments.device[0])
    if not arguments.attribute:
        print('timestamp={},{}'.format(ipc.ref_data().timestamp.tv_sec, ipc.ref_data().timestamp.tv_nsec))
        print('process_variable={}'.format(ipc.ref_data().process_variable))
        print('upper_threshold={}'.format(ipc.ref_data().upper_threshold))
        print('lower_threshold={}'.format(ipc.ref_data().lower_threshold))
        print('valve_state={}'.format(ipc.ref_data().valve_state))
        print('system_state={}'.format(ipc.ref_data().system_state))
    elif arguments.attribute.startswith('timestamp'):
        if '=' in arguments.attribute:
            attribute, values = arguments.attribute.split('=')
            tv_sec, tv_nsec = [int(x) for x in values.split(',')]
            ipc.ref_data().timestamp.tv_sec = tv_sec
            ipc.ref_data().timestamp.tv_nsec = tv_nsec
        else:
            print('timestamp={},{}'.format(ipc.ref_data().timestamp.tv_sec, ipc.ref_data().timestamp.tv_nsec))
    elif arguments.attribute.startswith('process_variable'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.ref_data().process_variable = float(value)
        else:
            print('process_variable={}'.format(ipc.ref_data().process_variable))
    elif arguments.attribute.startswith('upper_threshold'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            command = scr_rhc_ipc.RHCCommand(scr_rhc_ipc.RHCCommandId.UPPER_THRESHOLD, float(value))
            ipc.enqueue_command(command)
        else:
            print('upper_threshold={}'.format(ipc.ref_data().upper_threshold))
    elif arguments.attribute.startswith('lower_threshold'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            command = scr_rhc_ipc.RHCCommand(scr_rhc_ipc.RHCCommandId.LOWER_THRESHOLD, float(value))
            ipc.enqueue_command(command)
        else:
            print('lower_threshold={}'.format(ipc.ref_data().lower_threshold))
    elif arguments.attribute.startswith('valve_state'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.ref_data().valve_state = int(value)
        else:
            print('valve_state={}'.format(ipc.ref_data().valve_state))
    elif arguments.attribute.startswith('system_state'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.ref_data().system_state = int(value)
        else:
            print('system_state={}'.format(ipc.ref_data().system_state))
    elif arguments.attribute == 'run_start':
        command = scr_rhc_ipc.RHCCommand(scr_rhc_ipc.RHCCommandId.RUN_START, 0.0)
        ipc.enqueue_command(command)
    elif arguments.attribute == 'run_stop':
        command = scr_rhc_ipc.RHCCommand(scr_rhc_ipc.RHCCommandId.RUN_STOP, 0.0)
        ipc.enqueue_command(command)
    elif arguments.attribute == 'dry_air_on':
        command = scr_rhc_ipc.RHCCommand(scr_rhc_ipc.RHCCommandId.DRY_AIR_ON, 0.0)
        ipc.enqueue_command(command)
    elif arguments.attribute == 'dry_air_off':
        command = scr_rhc_ipc.RHCCommand(scr_rhc_ipc.RHCCommandId.DRY_AIR_OFF, 0.0)
        ipc.enqueue_command(command)
    else:
        print(arguments.attribute, '=', getattr(ipc, arguments.attribute))


if __name__ == '__main__':
    main()
