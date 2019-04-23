#!/usr/bin/python3

import configparser
import argparse
import scr_tcs_ipc


def main():
    '''Function to test C++ class SCR::TCSIPC from Python via pybind11'''
    parser = argparse.ArgumentParser(description='Test C++ class SCR::TCSIPC from Python via pybind11')
    parser.add_argument('-d', '--device', metavar='<device>', nargs=1, default=['tcs'], help='device')
    parser.add_argument('attribute', metavar='<attribute>', nargs='?', default='', help='attribute')
    arguments = parser.parse_args()
    ipc = scr_tcs_ipc.TCSIPC(arguments.device[0])
    if not arguments.attribute:
        #print('timestamp=({},{})'.format(ipc.ref_data().timestamp.tv_sec, ipc.ref_data().timestamp.tv_nsec))
        print('timestamp={}'.format(ipc.ref_data().timestamp))
        print('process_value_weights={}'.format([x for x in ipc.ref_data().process_value_weights]))
    elif arguments.attribute.startswith('timestamp'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            #timestamp = [int(x) for x in value.split(',')]
            #ipc.ref_data().timestamp.tv_sec = timestamp[0]
            #ipc.ref_data().timestamp.tv_nsec = timestamp[1]
            ipc.ref_data().timestamp = int(value)
        else:
            #print('timestamp=({},{})'.format(ipc.ref_data().timestamp.tv_sec, ipc.ref_data().timestamp.tv_nsec))
            print('timestamp={}'.format(ipc.ref_data().timestamp))
    elif arguments.attribute.startswith('process_value_weights'):
        if '=' in arguments.attribute:
            attribute, values = arguments.attribute.split('=')
            weights = [float(x) for x in values.split(',')]
            for i in range(min(len(ipc.ref_data().process_value_weights), len(weights))):
                ipc.ref_data().process_value_weights[i] = weights[i]
        else:
            print('process_value_weights={}'.format([x for x in ipc.ref_data().process_value_weights]))
    elif arguments.attribute.startswith('process_value_weight'):
        attribute, values = arguments.attribute.split('=')
        pos, value = values.split(',')
        command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.PROCESS_VALUE_WEIGHT, int(pos), float(value))
        ipc.enqueue_command(command, 0)
    elif arguments.attribute.startswith('process_value'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.PROCESS_VALUE, 0, float(value))
            ipc.enqueue_command(command, 0)
        else:
            print('process_value={}'.format(ipc.ref_data().process_value))
    elif arguments.attribute.startswith('setpoint_value'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.SETPOINT_VALUE, 0, float(value))
            ipc.enqueue_command(command, 0)
        else:
            print('setpoint_value={}'.format(ipc.ref_data().setpoint_value))
    elif arguments.attribute.startswith('offset_value'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.OFFSET_VALUE, 0, float(value))
            ipc.enqueue_command(command, 0)
        else:
            print('offset_value={}'.format(ipc.ref_data().offset_value))
    elif arguments.attribute.startswith('control_value'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.ref_data().control_value = float(value)
        else:
            print('control_value={}'.format(ipc.ref_data().control_value))
    elif arguments.attribute.startswith('proportional_gain'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.PROPORTIONAL_GAIN, 0, float(value))
            ipc.enqueue_command(command, 0)
        else:
            print('proportional_gain={}'.format(ipc.ref_data().proportional_gain))
    elif arguments.attribute.startswith('integral_gain'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.INTEGRAL_GAIN, 0, float(value))
            ipc.enqueue_command(command, 0)
        else:
            print('integral_gain={}'.format(ipc.ref_data().integral_gain))
    elif arguments.attribute.startswith('derivative_gain'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.DERIVATIVE_GAIN, 0, float(value))
            ipc.enqueue_command(command, 0)
        else:
            print('derivative_gain={}'.format(ipc.ref_data().derivative_gain))
    elif arguments.attribute.startswith('integral_limit'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.INTEGRAL_LIMIT, 0, float(value))
            ipc.enqueue_command(command, 0)
        else:
            print('integral_limit={}'.format(ipc.ref_data().integral_limit))
    elif arguments.attribute.startswith('back_calculation_gain'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.BACK_CALCULATION_GAIN, 0, float(value))
            ipc.enqueue_command(command, 0)
        else:
            print('back_calculation_gain={}'.format(ipc.ref_data().back_calculation_gain))
    elif arguments.attribute.startswith('control_limit'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.CONTROL_LIMIT, 0, float(value))
            ipc.enqueue_command(command, 0)
        else:
            print('control_limit={}'.format(ipc.ref_data().control_limit))
    elif arguments.attribute.startswith('error_deadband'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.ERROR_DEADBAND, 0, float(value))
            ipc.enqueue_command(command, 0)
        else:
            print('error_deadband={}'.format(ipc.ref_data().error_deadband))
    elif arguments.attribute.startswith('error_transition_band'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.ERROR_TRANSITION_BAND, 0, float(value))
            ipc.enqueue_command(command, 0)
        else:
            print('error_transition_band={}'.format(ipc.ref_data().error_transition_band))
    elif arguments.attribute.startswith('sampling_interval'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.SAMPLING_INTERVAL, int(value), 0.0)
            ipc.enqueue_command(command, 0)
        else:
            print('sampling_interval={}'.format(ipc.ref_data().sampling_interval))
    elif arguments.attribute.startswith('system_state'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.ref_data().system_state = int(value)
        else:
            print('system_state={}'.format(ipc.ref_data().system_state))
    elif arguments.attribute == 'run_start':
        command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.RUN_START, 0, 0.0)
        ipc.enqueue_command(command, 0)
    elif arguments.attribute == 'run_stop':
        command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.RUN_STOP, 0, 0.0)
        ipc.enqueue_command(command, 0)
    else:
        print(arguments.attribute, '=', getattr(ipc, arguments.attribute))


if __name__ == '__main__':
    main()
