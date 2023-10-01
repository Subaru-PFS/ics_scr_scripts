#!/usr/bin/python3

import argparse
from scr_tcs_ipc import TCS


def main():
    '''Function to test C++ class SCR::IPC::TCS from Python via pybind11'''
    parser = argparse.ArgumentParser(description='Test C++ class SCR::IPC::TCS from Python via pybind11')
    parser.add_argument('-d', '--device', metavar='<device>', nargs=1, default=['tcs'], help='device')
    parser.add_argument('attribute', metavar='<attribute>', nargs='?', default='', help='attribute')
    arguments = parser.parse_args()
    ipc = TCS(arguments.device[0])
    if not arguments.attribute:
        print('timestamp={}'.format(ipc.ref_data().timestamp.to_dict()))
        print('process_value={}'.format(ipc.ref_data().process_value))
        print('setpoint_value={}'.format(ipc.ref_data().setpoint_value))
        print('offset_value={}'.format(ipc.ref_data().offset_value))
        print('control_value={}'.format(ipc.ref_data().control_value))
        print('proportional_gain={}'.format(ipc.ref_data().proportional_gain))
        print('integral_gain={}'.format(ipc.ref_data().integral_gain))
        print('derivative_gain={}'.format(ipc.ref_data().derivative_gain))
        print('integral_limit={}'.format(ipc.ref_data().integral_limit))
        print('control_lower_limit={}'.format(ipc.ref_data().control_lower_limit))
        print('control_upper_limit={}'.format(ipc.ref_data().control_upper_limit))
        print('error_deadband={}'.format(ipc.ref_data().error_deadband))
        print('error_transition_band={}'.format(ipc.ref_data().error_transition_band))
        print('sampling_interval={}'.format(ipc.ref_data().sampling_interval))
        print('system_state={}'.format(ipc.ref_data().system_state))
        print('process_value_weights={}'.format([x for x in ipc.ref_data().process_value_weights]))
    elif arguments.attribute.startswith('timestamp'):
        if '=' in arguments.attribute:
            attribute, values = arguments.attribute.split('=')
            tv_sec, tv_nsec = [int(x) for x in values.split(',')]
            ipc.ref_data().timestamp.tv_sec = tv_sec
            ipc.ref_data().timestamp.tv_nsec = tv_nsec
        else:
            print('timestamp={}'.format(ipc.ref_data().timestamp.to_dict()))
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
        ipc.enqueue_command(TCS.ProcessValueWeight(int(pos), float(value)))
    elif arguments.attribute.startswith('process_value'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS.ProcessValue(float(value)))
        else:
            print('process_value={}'.format(ipc.ref_data().process_value))
    elif arguments.attribute.startswith('setpoint_value'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS.SetpointValue(float(value)))
        else:
            print('setpoint_value={}'.format(ipc.ref_data().setpoint_value))
    elif arguments.attribute.startswith('offset_value'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS.OffsetValue(float(value)))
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
            ipc.enqueue_command(TCS.ProportionalGain(float(value)))
        else:
            print('proportional_gain={}'.format(ipc.ref_data().proportional_gain))
    elif arguments.attribute.startswith('integral_gain'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS.IntegralGain(float(value)))
        else:
            print('integral_gain={}'.format(ipc.ref_data().integral_gain))
    elif arguments.attribute.startswith('derivative_gain'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS.DerivativeGain(float(value)))
        else:
            print('derivative_gain={}'.format(ipc.ref_data().derivative_gain))
    elif arguments.attribute.startswith('integral_limit'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS.IntegralLimit(float(value)))
        else:
            print('integral_limit={}'.format(ipc.ref_data().integral_limit))
    elif arguments.attribute.startswith('control_lower_limit'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS.ControlLowerLimit(float(value)))
        else:
            print('control_lower_limit={}'.format(ipc.ref_data().control_lower_limit))
    elif arguments.attribute.startswith('control_upper_limit'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS.ControlUpperLimit(float(value)))
        else:
            print('control_upper_limit={}'.format(ipc.ref_data().control_upper_limit))
    elif arguments.attribute.startswith('error_deadband'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS.ErrorDeadband(float(value)))
        else:
            print('error_deadband={}'.format(ipc.ref_data().error_deadband))
    elif arguments.attribute.startswith('error_transition_band'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS.ErrorTransitionBand(float(value)))
        else:
            print('error_transition_band={}'.format(ipc.ref_data().error_transition_band))
    elif arguments.attribute.startswith('sampling_interval'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS.SamplingInterval(int(value)))
        else:
            print('sampling_interval={}'.format(ipc.ref_data().sampling_interval))
    elif arguments.attribute.startswith('system_state'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.ref_data().system_state = int(value)
        else:
            print('system_state={}'.format(ipc.ref_data().system_state))
    elif arguments.attribute == 'run_start':
        ipc.enqueue_command(TCS.RunStart())
    elif arguments.attribute == 'run_stop':
        ipc.enqueue_command(TCS.RunStop())
    else:
        print(arguments.attribute, '=', getattr(ipc, arguments.attribute))


if __name__ == '__main__':
    main()
