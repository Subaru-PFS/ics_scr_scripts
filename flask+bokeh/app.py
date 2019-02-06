#!/usr/bin/env python
from flask import Flask


app = Flask(__name__)
app.config['SECRET_KEY'] = 'D9LbAfrEEZncnOizKpi335Ivgk59+OqRKD4GyC9PK3uq6zciLCfliIxWxb1MuMNv77kuNcNLwRcgRTt3'
app.config['LOG_DIR'] = '/home/hyoshida/src/pfs-sbr-id/log'


from routes import *


if __name__ == '__main__':

    import signal
    signal.signal(signal.SIGINT, signal.SIG_DFL)
    app.run(host='0.0.0.0', port=30001, debug=True)
