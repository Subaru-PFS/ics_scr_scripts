#!/usr/bin/python3

import argparse
import edgetech_htpb


def main():
    '''Function to test C++ class Edgetech::HTPB from Python via pybind11'''
    parser = argparse.ArgumentParser(description='Test C++ class Edgetech::HTPB from Python via pybind11')
    parser.add_argument('-a', '--address', metavar='<address>', nargs=1, default=['133.40.165.151'], help='address')
    parser.add_argument('-p', '--port', metavar='<port>', nargs=1, default=['2101'], help='port')
    parser.add_argument('-t', '--timeout', metavar='<timeout>', nargs=1, type=int, default=500, help='timeout')
    arguments = parser.parse_args()
    htpb = edgetech_htpb.HTPB(arguments.address[0], arguments.port[0], arguments.timeout)
    print(htpb.get_data())


if __name__ == '__main__':
    main()
