#!/usr/bin/env python
import simplejson as json
from threading import Lock
from flask import Flask, render_template, session, request
from flask_socketio import SocketIO, emit, join_room, leave_room, close_room, rooms, disconnect

# Set this variable to "threading", "eventlet" or "gevent" to test the
# different async modes, or leave it set to None for the application to choose
# the best option based on installed packages.
async_mode = None

app = Flask(__name__)
app.config['SECRET_KEY'] = 'fHkDUGtm5ZrqtIrlDV2X/UslVkj6z0CEe9tbZBR67dxFA/6ChhSYf7rXy6uSExZRvwykvqxutK+Vwz8s'
socketio = SocketIO(app, async_mode=async_mode)
thread = None
thread_lock = Lock()


import smc_hrz_relay
smc1 = smc_hrz_relay.Relay('smc1')
smc1.start()
smc2 = smc_hrz_relay.Relay('smc2')
smc2.start()


import keys_34972a_34901a_relay
keys1 = keys_34972a_34901a_relay.Relay('keys1')
keys1.start()
keys2 = keys_34972a_34901a_relay.Relay('keys2')
keys2.start()
keys3 = keys_34972a_34901a_relay.Relay('keys3')
keys3.start()


import etn_pdu_relay
etn1 = etn_pdu_relay.Relay('etn1')
etn1.start()
etn2 = etn_pdu_relay.Relay('etn2')
etn2.start()
etn3 = etn_pdu_relay.Relay('etn3')
etn3.start()


import scr_tcs_relay
tcs = scr_tcs_relay.Relay('tcs')
tcs.start()


import mhs_enu_relay
enu1 = mhs_enu_relay.Relay('enu1')
enu1.start()
enu2 = mhs_enu_relay.Relay('enu2')
enu2.start()
enu3 = mhs_enu_relay.Relay('enu3')
enu3.start()
enu4 = mhs_enu_relay.Relay('enu4')
enu4.start()


import scr_tcs1_relay
tcs1 = scr_tcs1_relay.Relay('tcs1')
tcs1.start()


def background_thread():
    """Example of how to send server generated events to clients."""
    count = 0
    while True:
        socketio.sleep(0.1)
        status = smc1.status()
        if status is not None:
            count += 1
            socketio.emit('smc1', {'data': json.dumps(status), 'count': count}, namespace='/test')
        status = smc2.status()
        if status is not None:
            count += 1
            socketio.emit('smc2', {'data': json.dumps(status), 'count': count}, namespace='/test')
        status = keys1.status()
        if status is not None:
            count += 1
            socketio.emit('keys1', {'data': json.dumps(status), 'count': count}, namespace='/test')
        status = keys2.status()
        if status is not None:
            count += 1
            socketio.emit('keys2', {'data': json.dumps(status), 'count': count}, namespace='/test')
        status = keys3.status()
        if status is not None:
            count += 1
            socketio.emit('keys3', {'data': json.dumps(status), 'count': count}, namespace='/test')
        status = etn1.status()
        if status is not None:
            count += 1
            socketio.emit('etn1', {'data': json.dumps(status), 'count': count}, namespace='/test')
        status = etn2.status()
        if status is not None:
            count += 1
            socketio.emit('etn2', {'data': json.dumps(status), 'count': count}, namespace='/test')
        status = etn3.status()
        if status is not None:
            count += 1
            socketio.emit('etn3', {'data': json.dumps(status), 'count': count}, namespace='/test')
        status = tcs.status()
        if status is not None:
            count += 1
            socketio.emit('tcs', {'data': json.dumps(status), 'count': count}, namespace='/test')
        status = enu1.status()
        if status is not None:
            count += 1
            socketio.emit('enu1', {'data': json.dumps(status), 'count': count}, namespace='/test')
        status = enu2.status()
        if status is not None:
            count += 1
            socketio.emit('enu2', {'data': json.dumps(status), 'count': count}, namespace='/test')
        status = enu3.status()
        if status is not None:
            count += 1
            socketio.emit('enu3', {'data': json.dumps(status), 'count': count}, namespace='/test')
        status = enu4.status()
        if status is not None:
            count += 1
            socketio.emit('enu4', {'data': json.dumps(status), 'count': count}, namespace='/test')
        status = tcs1.status()
        if status is not None:
            count += 1
            socketio.emit('tcs1', {'data': json.dumps(status), 'count': count}, namespace='/test')


@socketio.on('smc1-set', namespace='/test')
def smc1_set(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit(
        'my_response', {
            'data': 'SMC1 Setpoint = ' + message['temperature'],
            'count': session['receive_count']
        }
    )
    temperature = float(message['temperature'])
    smc1.execute(('set_temperature', temperature))


@socketio.on('smc2-set', namespace='/test')
def smc2_set(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit(
        'my_response', {
            'data': 'SMC2 Setpoint = ' + message['temperature'],
            'count': session['receive_count']
        }
    )
    temperature = float(message['temperature'])
    smc2.execute(('set_temperature', temperature))


@socketio.on('tcs-set', namespace='/test')
def tcs_set(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit(
        'my_response', {
            'data': 'TCS Setpoint = ' + message['temperature'],
            'count': session['receive_count']
        }
    )
    temperature = float(message['temperature'])
    tcs.execute(('setpoint_value', temperature))


@app.route('/')
def index():
    return render_template('index.html', async_mode=socketio.async_mode)


@socketio.on('my_event', namespace='/test')
def test_message(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': message['data'], 'count': session['receive_count']})


@socketio.on('my_broadcast_event', namespace='/test')
def test_broadcast_message(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit(
        'my_response', {
            'data': message['data'],
            'count': session['receive_count']
        }, broadcast=True
    )


@socketio.on('join', namespace='/test')
def join(message):
    join_room(message['room'])
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit(
        'my_response', {
            'data': 'In rooms: ' + ', '.join(rooms()),
            'count': session['receive_count']
        }
    )


@socketio.on('leave', namespace='/test')
def leave(message):
    leave_room(message['room'])
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit(
        'my_response', {
            'data': 'In rooms: ' + ', '.join(rooms()),
            'count': session['receive_count']
        }
    )


@socketio.on('close_room', namespace='/test')
def close(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit(
        'my_response', {
            'data': 'Room ' + message['room'] + ' is closing.',
            'count': session['receive_count']
        },
        room=message['room']
    )
    close_room(message['room'])


@socketio.on('my_room_event', namespace='/test')
def send_room_message(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit(
        'my_response', {
            'data': message['data'],
            'count': session['receive_count']
        },
        room=message['room']
    )


@socketio.on('disconnect_request', namespace='/test')
def disconnect_request():
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'Disconnected!', 'count': session['receive_count']})
    disconnect()


@socketio.on('my_ping', namespace='/test')
def ping_pong():
    emit('my_pong')


@socketio.on('connect', namespace='/test')
def test_connect():
    global thread
    with thread_lock:
        if thread is None:
            thread = socketio.start_background_task(target=background_thread)
    emit('my_response', {'data': 'Connected', 'count': 0})


@socketio.on('disconnect', namespace='/test')
def test_disconnect():
    print('Client disconnected', request.sid)


if __name__ == '__main__':
    import signal
    signal.signal(signal.SIGINT, signal.SIG_DFL)
    socketio.run(app, host='0.0.0.0', port=25000, debug=True)
