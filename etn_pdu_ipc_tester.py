#!/usr/bin/python3

import argparse
from etn_pdu_ipc import PDU


def main():
    '''Function to test C++ class ETN::IPC::PDU from Python via pybind11'''
    parser = argparse.ArgumentParser(description='Test C++ class ETN::IPC::PDU from Python via pybind11')
    parser.add_argument('-d', '--device', metavar='<device>', nargs=1, default=['etn1'], help='device')
    parser.add_argument('attribute', metavar='<attribute>', nargs='?', default='', help='attribute')
    arguments = parser.parse_args()
    ipc = PDU(arguments.device[0])
    if not arguments.attribute:
        print('timestamp={}'.format(ipc.ref_data().timestamp.to_dict()))
        print('states={}'.format([x for x in ipc.ref_data().states]))
    elif arguments.attribute.startswith('timestamp'):
        if '=' in arguments.attribute:
            attribute, values = arguments.attribute.split('=')
            tv_sec, tv_nsec = [int(x) for x in values.split(',')]
            ipc.ref_data().timestamp.tv_sec = tv_sec
            ipc.ref_data().timestamp.tv_nsec = tv_nsec
        else:
            print('timestamp={}'.format(ipc.ref_data().timestamp.to_dict()))
    elif arguments.attribute.startswith('states'):
        if '=' in arguments.attribute:
            attribute, values = arguments.attribute.split('=')
            states = [int(x) for x in values.split(',')]
            for i in range(min(len(ipc.ref_data().states), len(states))):
                ipc.ref_data().states[i] = states[i]
        else:
            print('states={}'.format([x for x in ipc.ref_data().states]))
    elif arguments.attribute.startswith('set_state'):
        attribute, values = arguments.attribute.split('=')
        outlet, state = [int(x) for x in values.split(',')]
        ipc.enqueue_command(PDU.SetState(outlet, state))
    elif arguments.attribute.startswith('turn_on'):
        attribute, value = arguments.attribute.split('=')
        outlet = int(value)
        ipc.enqueue_command(PDU.TurnOn(outlet))
    elif arguments.attribute.startswith('turn_off'):
        attribute, value = arguments.attribute.split('=')
        outlet = int(value)
        ipc.enqueue_command(PDU.TurnOff(outlet))
    else:
        print('{}={}'.format(arguments.attribute, getattr(ipc, arguments.attribute)))


if __name__ == '__main__':
    main()
