#!/usr/bin/python3

import argparse
from scr_tcs1_ipc import TCS1


def main():
    '''Function to test C++ class SCR::IPC::TCS1 from Python via pybind11'''
    parser = argparse.ArgumentParser(description='Test C++ class SCR::IPC::TCS1 from Python via pybind11')
    parser.add_argument('-d', '--device', metavar='<device>', nargs=1, default=['tcs1'], help='device')
    parser.add_argument('attribute', metavar='<attribute>', nargs='?', default='', help='attribute')
    arguments = parser.parse_args()
    ipc = TCS1(arguments.device[0])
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
        ipc.enqueue_command(TCS1.ProcessValueWeight(int(pos), float(value)))
    elif arguments.attribute.startswith('process_value'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS1.ProcessValue(float(value)))
        else:
            print('process_value={}'.format(ipc.ref_data().process_value))
    elif arguments.attribute.startswith('setpoint_value'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS1.SetpointValue(float(value)))
        else:
            print('setpoint_value={}'.format(ipc.ref_data().setpoint_value))
    elif arguments.attribute.startswith('offset_value'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS1.OffsetValue(float(value)))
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
            ipc.enqueue_command(TCS1.ProportionalGain(float(value)))
        else:
            print('proportional_gain={}'.format(ipc.ref_data().proportional_gain))
    elif arguments.attribute.startswith('integral_gain'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS1.IntegralGain(float(value)))
        else:
            print('integral_gain={}'.format(ipc.ref_data().integral_gain))
    elif arguments.attribute.startswith('derivative_gain'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS1.DerivativeGain(float(value)))
        else:
            print('derivative_gain={}'.format(ipc.ref_data().derivative_gain))
    elif arguments.attribute.startswith('integral_limit'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS1.IntegralLimit(float(value)))
        else:
            print('integral_limit={}'.format(ipc.ref_data().integral_limit))
    elif arguments.attribute.startswith('control_lower_limit'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS1.ControlLowerLimit(float(value)))
        else:
            print('control_lower_limit={}'.format(ipc.ref_data().control_lower_limit))
    elif arguments.attribute.startswith('control_upper_limit'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS1.ControlUpperLimit(float(value)))
        else:
            print('control_upper_limit={}'.format(ipc.ref_data().control_upper_limit))
    elif arguments.attribute.startswith('sampling_interval'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.enqueue_command(TCS1.SamplingInterval(int(value)))
        else:
            print('sampling_interval={}'.format(ipc.ref_data().sampling_interval))
    elif arguments.attribute.startswith('system_state'):
        if '=' in arguments.attribute:
            attribute, value = arguments.attribute.split('=')
            ipc.ref_data().system_state = int(value)
        else:
            print('system_state={}'.format(ipc.ref_data().system_state))
    elif arguments.attribute == 'run_start':
        ipc.enqueue_command(TCS1.RunStart())
    elif arguments.attribute == 'run_stop':
        ipc.enqueue_command(TCS1.RunStop())
    else:
        print(arguments.attribute, '=', getattr(ipc, arguments.attribute))


if __name__ == '__main__':
    main()
