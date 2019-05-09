#!/usr/bin/env python
from eventlet import monkey_patch
monkey_patch()
from flask import Flask
from eventlet import listen
from eventlet.wsgi import server


app = Flask(__name__)
app.config['SECRET_KEY'] = 'D9LbAfrEEZncnOizKpi335Ivgk59+OqRKD4GyC9PK3uq6zciLCfliIxWxb1MuMNv77kuNcNLwRcgRTt3'
app.config['LOG_DIR'] = '/home/hiro/src/pfs-sbr-id/log'


from routes import *


if __name__ == '__main__':

    import signal
    signal.signal(signal.SIGINT, signal.SIG_DFL)
    server(listen(('0.0.0.0', 30001)), app)
