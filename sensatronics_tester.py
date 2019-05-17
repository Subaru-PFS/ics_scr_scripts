#!/usr/bin/python3

import argparse
import sensatronics


def main():
    '''Function to test C++ class Sensatronics::U16 from Python via pybind11'''
    parser = argparse.ArgumentParser(description='Test C++ class Sensatronics::U16 from Python via pybind11')
    parser.add_argument('-a', '--address', metavar='<address>', nargs=1, default=['127.0.0.1'], help='address')
    parser.add_argument('-t', '--timeout', metavar='<timeout>', nargs=1, type=int, default=1, help='timeout')
    arguments = parser.parse_args()
    u16 = sensatronics.U16(arguments.address[0], arguments.timeout)
    print(u16.get_data())


if __name__ == '__main__':
    main()
