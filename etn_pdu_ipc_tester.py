#!/usr/bin/python3

import configparser
import argparse
import etn_pdu_ipc


def main():
    '''Function to test C++ class ETN::PDUIPC from Python via pybind11'''
    parser = argparse.ArgumentParser(description='Test C++ class ETN::PDUIPC from Python via pybind11')
    parser.add_argument('-d', '--device', metavar='<device>', nargs=1, default=['etn1'], help='device')
    parser.add_argument('attribute', metavar='<attribute>', nargs='?', default='', help='attribute')
    arguments = parser.parse_args()
    ipc = etn_pdu_ipc.PDUIPC(arguments.device[0])
    if not arguments.attribute:
        print('timestamp={},{}'.format(ipc.ref_data().timestamp.tv_sec, ipc.ref_data().timestamp.tv_nsec))
        print('states={}'.format([x for x in ipc.ref_data().states]))
    elif arguments.attribute.startswith('timestamp'):
        if '=' in arguments.attribute:
            attribute, values = arguments.attribute.split('=')
            tv_sec, tv_nsec = [int(x) for x in values.split(',')]
            ipc.ref_data().timestamp.tv_sec = tv_sec
            ipc.ref_data().timestamp.tv_nsec = tv_nsec
        else:
            print('timestamp={},{}'.format(ipc.ref_data().timestamp.tv_sec, ipc.ref_data().timestamp.tv_nsec))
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
        command = etn_pdu_ipc.PDUCommand(etn_pdu_ipc.PDUCommandId.SET_STATE, outlet, state)
        ipc.enqueue_command(command, 0)
    elif arguments.attribute.startswith('turn_on'):
        attribute, value = arguments.attribute.split('=')
        outlet = int(value)
        command = etn_pdu_ipc.PDUCommand(etn_pdu_ipc.PDUCommandId.TURN_ON, outlet, 0)
        ipc.enqueue_command(command, 0)
    elif arguments.attribute.startswith('turn_off'):
        attribute, value = arguments.attribute.split('=')
        outlet = int(value)
        command = etn_pdu_ipc.PDUCommand(etn_pdu_ipc.PDUCommandId.TURN_OFF, outlet, 0)
        ipc.enqueue_command(command, 0)
    else:
        print('{}={}'.format(arguments.attribute, getattr(ipc, arguments.attribute)))


if __name__ == '__main__':
    main()
