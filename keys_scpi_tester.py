#!/usr/bin/python

import socket


class Socket:
    '''Socket class'''

    def __init__(self, family=socket.AF_INET, type=socket.SOCK_STREAM, proto=0, fileno=None):
        self._s = socket.socket(family, type, proto, fileno)

    def __del__(self):
        del self._s

    def connect(self, address):
        self._s.connect(address)

    def close(self):
        self._s.close()

    def sendall(self, bytes, flags=0):
        self._s.sendall(bytes, flags)

    def readn(self, size):
        bytes = b''
        m = 0
        while size > 0:
            n = self._s.recv(size)
            if n == 0:
                raise ConnectionError
            m += n
            size -= n
        return bytes

    def readline(self):
        line = ''
        while True:
            c = self._s.recv(1)
            if c == '\n':
                break
            line += c
        return line


if __name__ == '__main__':

    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--host', metavar='<host>', default='localhost')
    parser.add_argument('--port', metavar='<port>', type=int, default=5025)
    args = parser.parse_args()
    s = Socket()
    s.connect((args.host, args.port))
    s.sendall('CONFIGURE:TEMPERATURE TCOUPLE,J,(@101)\n')
    s.sendall('ROUTE:SCAN (@101)\n')
    s.sendall('TRIGGER:COUNT 1\n')
    s.sendall('READ?\n')
    print(s.readline())
    s.close()
