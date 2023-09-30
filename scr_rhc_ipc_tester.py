#!/usr/bin/python3

import argparse
from scr_rhc_ipc import RHC


def main():
    '''Function to test C++ class SCR::IPC::RHC from Python via pybind11'''
    parser = argparse.ArgumentParser(description='Test C++ class SCR::IPC::RHC from Python via pybind11')
    parser.add_argument('-d', '--device', metavar='<device>', nargs=1, default=['rhc'], help='device')
    parser.add_argument('attribute', metavar='<attribute>', nargs='?', default='', help='attribute')
    arguments = parser.parse_args()
    ipc = RHC(arguments.device[0])
    if not arguments.attribute:
        print('timestamp={}'.format(ipc.ref_data().timestamp.to_dict()))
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
            print('timestamp={}'.format(ipc.ref_data().timestamp.to_dict()))
    elif arguments.attribute.startswith('process_variable'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.ref_data().process_variable = float(value)
        else:
            print('process_variable={}'.format(ipc.ref_data().process_variable))
    elif arguments.attribute.startswith('upper_threshold'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(RHC.UpperThreshold(float(value)))
        else:
            print('upper_threshold={}'.format(ipc.ref_data().upper_threshold))
    elif arguments.attribute.startswith('lower_threshold'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(RHC.LowerThreshold(float(value)))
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
        ipc.enqueue_command(RHC.RunStart())
    elif arguments.attribute == 'run_stop':
        ipc.enqueue_command(RHC.RunStop())
    elif arguments.attribute == 'dry_air_on':
        ipc.enqueue_command(RHC.DryAirOn())
    elif arguments.attribute == 'dry_air_off':
        ipc.enqueue_command(RHC.DryAirOff())
    else:
        print(arguments.attribute, '=', getattr(ipc, arguments.attribute))


if __name__ == '__main__':
    main()
