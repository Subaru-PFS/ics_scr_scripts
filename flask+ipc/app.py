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


from keys_34972a_34901a_ipc import DAQIPC
from etn_pdu_ipc import PDUIPC, PDUCommand, PDUCommandId
from smc_hrz_ipc import HRZIPC, HRZCommand, HRZCommandId
from scr_tcs_ipc import TCSIPC, TCSCommand, TCSCommandId
from mhs_enu_ipc import ENUIPC
from scr_tcs1_ipc import TCS1IPC, TCS1Command, TCS1CommandId


keys1 = DAQIPC('keys1')
keys2 = DAQIPC('keys2')
keys3 = DAQIPC('keys3')
etn1 = PDUIPC('etn1')
etn2 = PDUIPC('etn2')
etn3 = PDUIPC('etn3')
smc1 = HRZIPC('smc1')
smc2 = HRZIPC('smc2')
tcs = TCSIPC('tcs')
enu1 = ENUIPC('enu1')
enu2 = ENUIPC('enu2')
enu3 = ENUIPC('enu3')
enu4 = ENUIPC('enu4')
tcs1 = TCS1IPC('tcs1')


def background_thread():
    """Example of how to send server generated events to clients."""

    keys1_last_timestamp = 0
    keys2_last_timestamp = 0
    keys3_last_timestamp = 0
    etn1_last_timestamp = 0
    etn2_last_timestamp = 0
    etn3_last_timestamp = 0
    smc1_last_timestamp = 0
    smc2_last_timestamp = 0
    tcs_last_timestamp = 0
    enu1_last_timestamp = 0
    enu2_last_timestamp = 0
    enu3_last_timestamp = 0
    enu4_last_timestamp = 0
    tcs1_last_timestamp = 0

    count = 0
    while True:
        socketio.sleep(0.1)

        data = keys1.ref_data()
        if keys1_last_timestamp != data.timestamp:
            count += 1
            keys1_last_timestamp = data.timestamp
            socketio.emit('keys1', {'data': json.dumps({
                'device': 'keys1', 'timestamp': [data.timestamp, 0], 'data': [x for x in data.readings]
            }), 'count': count}, namespace='/test')
        data = keys2.ref_data()
        if keys2_last_timestamp != data.timestamp:
            count += 1
            keys2_last_timestamp = data.timestamp
            socketio.emit('keys2', {'data': json.dumps({
                'device': 'keys2', 'timestamp': [data.timestamp, 0], 'data': [x for x in data.readings]
            }), 'count': count}, namespace='/test')
        data = keys3.ref_data()
        if keys3_last_timestamp != data.timestamp:
            count += 1
            keys3_last_timestamp = data.timestamp
            socketio.emit('keys3', {'data': json.dumps({
                'device': 'keys3', 'timestamp': [data.timestamp, 0], 'data': [x for x in data.readings]
            }), 'count': count}, namespace='/test')

        data = etn1.ref_data()
        if etn1_last_timestamp != data.timestamp:
            count += 1
            etn1_last_timestamp = data.timestamp
            socketio.emit('etn1', {'data': json.dumps({
                'device': 'etn1', 'timestamp': [data.timestamp, 0], 'data': [x for x in data.states]
            }), 'count': count}, namespace='/test')
        data = etn2.ref_data()
        if etn2_last_timestamp != data.timestamp:
            count += 1
            etn2_last_timestamp = data.timestamp
            socketio.emit('etn2', {'data': json.dumps({
                'device': 'etn2', 'timestamp': [data.timestamp, 0], 'data': [x for x in data.states]
            }), 'count': count}, namespace='/test')
        data = etn3.ref_data()
        if etn3_last_timestamp != data.timestamp:
            count += 1
            etn3_last_timestamp = data.timestamp
            socketio.emit('etn3', {'data': json.dumps({
                'device': 'etn3', 'timestamp': [data.timestamp, 0], 'data': [x for x in data.states]
            }), 'count': count}, namespace='/test')

        data = smc1.ref_data()
        if smc1_last_timestamp != data.timestamp:
            count += 1
            smc1_last_timestamp = data.timestamp
            socketio.emit('smc1', {'data': json.dumps({
                'device': 'smc1', 'timestamp': [data.timestamp, 0], 'data': [x for x in data.registers]
            }), 'count': count}, namespace='/test')
        data = smc2.ref_data()
        if smc2_last_timestamp != data.timestamp:
            count += 1
            smc2_last_timestamp = data.timestamp
            socketio.emit('smc2', {'data': json.dumps({
                'device': 'smc2', 'timestamp': [data.timestamp, 0], 'data': [x for x in data.registers]
            }), 'count': count}, namespace='/test')
        
        data = tcs.ref_data()
        if tcs_last_timestamp != data.timestamp:
            count += 1
            tcs_last_timestamp = data.timestamp
            socketio.emit('tcs', {'data': json.dumps({
                'device': 'tcs',
                'timestamp': [data.timestamp, 0],
                'process_value': data.process_value,
                'setpoint_value': data.setpoint_value,
                'offset_value': data.offset_value,
                'control_value': data.control_value,
                'proportional_gain': data.proportional_gain,
                'integral_gain': data.integral_gain,
                'derivative_gain': data.derivative_gain,
                'integral_limit': data.integral_limit,
                'back_calculation_gain': data.back_calculation_gain,
                'control_limit': data.control_limit,
                'control_hysteresis': data.control_hysteresis,
                'sampling_interval': data.sampling_interval,
                'system_state': data.system_state,
                'process_value_weights': [x for x in data.process_value_weights]
            }), 'count': count}, namespace='/test')

        data = enu1.ref_data()
        if enu1_last_timestamp != data.timestamp.tv_sec:
            count += 1
            enu1_last_timestamp = data.timestamp.tv_sec
            socketio.emit('enu1', {'data': json.dumps({
                'device': 'enu1', 'timestamp': [data.timestamp.tv_sec, data.timestamp.tv_nsec], 'data': [x for x in data.temps]
            }), 'count': count}, namespace='/test')
        data = enu2.ref_data()
        if enu2_last_timestamp != data.timestamp.tv_sec:
            count += 1
            enu2_last_timestamp = data.timestamp.tv_sec
            socketio.emit('enu2', {'data': json.dumps({
                'device': 'enu2', 'timestamp': [data.timestamp.tv_sec, data.timestamp.tv_nsec], 'data': [x for x in data.temps]
            }), 'count': count}, namespace='/test')
        data = enu3.ref_data()
        if enu3_last_timestamp != data.timestamp.tv_sec:
            count += 1
            enu3_last_timestamp = data.timestamp.tv_sec
            socketio.emit('enu3', {'data': json.dumps({
                'device': 'enu3', 'timestamp': [data.timestamp.tv_sec, data.timestamp.tv_nsec], 'data': [x for x in data.temps]
            }), 'count': count}, namespace='/test')
        data = enu4.ref_data()
        if enu4_last_timestamp != data.timestamp.tv_sec:
            count += 1
            enu4_last_timestamp = data.timestamp.tv_sec
            socketio.emit('enu4', {'data': json.dumps({
                'device': 'enu4', 'timestamp': [data.timestamp.tv_sec, data.timestamp.tv_nsec], 'data': [x for x in data.temps]
            }), 'count': count}, namespace='/test')

        data = tcs1.ref_data()
        if tcs1_last_timestamp != data.timestamp:
            count += 1
            tcs1_last_timestamp = data.timestamp
            socketio.emit('tcs1', {'data': json.dumps({
                'device': 'tcs1',
                'timestamp': [data.timestamp, 0],
                'process_value': data.process_value,
                'setpoint_value': data.setpoint_value,
                'offset_value': data.offset_value,
                'control_value': data.control_value,
                'proportional_gain': data.proportional_gain,
                'integral_gain': data.integral_gain,
                'derivative_gain': data.derivative_gain,
                'integral_limit': data.integral_limit,
                'back_calculation_gain': data.back_calculation_gain,
                'control_limit': data.control_limit,
                'control_hysteresis': data.control_hysteresis,
                'sampling_interval': data.sampling_interval,
                'system_state': data.system_state,
                'process_value_weights': [x for x in data.process_value_weights]
            }), 'count': count}, namespace='/test')


@socketio.on('etn1-set', namespace='/test')
def etn1_set(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'etn1-set: outlet={}, state={}'.format(message['outlet'], message['state']), 'count': session['receive_count']})
    outlet = int(message['outlet'])
    state = int(message['state'])
    etn1.enqueue_command(PDUCommand(PDUCommandId.SET_STATE, outlet, state), 0)


@socketio.on('etn2-set', namespace='/test')
def etn2_set(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'etn2-set: outlet={}, state={}'.format(message['outlet'], message['state']), 'count': session['receive_count']})
    outlet = int(message['outlet'])
    state = int(message['state'])
    etn2.enqueue_command(PDUCommand(PDUCommandId.SET_STATE, outlet, state), 0)


@socketio.on('etn3-set', namespace='/test')
def etn3_set(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'etn3-set: outlet={}, state={}'.format(message['outlet'], message['state']), 'count': session['receive_count']})
    outlet = int(message['outlet'])
    state = int(message['state'])
    etn3.enqueue_command(PDUCommand(PDUCommandId.SET_STATE, outlet, state), 0)


@socketio.on('smc1-set', namespace='/test')
def smc1_set(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'smc1-set: temperature=' + message['temperature'], 'count': session['receive_count']})
    temperature = float(message['temperature'])
    smc1.enqueue_command(HRZCommand(HRZCommandId.SET_TEMPERATURE, round(1e1 * temperature)), 0)


@socketio.on('smc1-run', namespace='/test')
def smc1_run(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'smc1-run: state=' + str(message['state']), 'count': session['receive_count']})
    state = bool(message['state'])
    smc1.enqueue_command(HRZCommand(HRZCommandId.RUN_START if state else HRZCommandId.RUN_STOP, 0), 0)


@socketio.on('smc2-set', namespace='/test')
def smc2_set(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'smc2-set: temperature=' + message['temperature'], 'count': session['receive_count']})
    temperature = float(message['temperature'])
    smc2.enqueue_command(HRZCommand(HRZCommandId.SET_TEMPERATURE, round(1e1 * temperature)), 0)


@socketio.on('smc2-run', namespace='/test')
def smc2_run(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'smc2-run: state=' + str(message['state']), 'count': session['receive_count']})
    state = bool(message['state'])
    smc2.enqueue_command(HRZCommand(HRZCommandId.RUN_START if state else HRZCommandId.RUN_STOP, 0), 0)


@socketio.on('tcs-run', namespace='/test')
def tcs_run(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs-run: state=' + str(message['state']), 'count': session['receive_count']})
    state = bool(message['state'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.RUN_START if state else TCSCommandId.RUN_STOP, 0, 0.0), 0)


@socketio.on('tcs-set-sv', namespace='/test')
def tcs_set_sv(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs-set-sv: value={}'.format(message['value']), 'count': session['receive_count']})
    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.SETPOINT_VALUE, 0, value), 0)


@socketio.on('tcs-set-sv-offset', namespace='/test')
def tcs_set_sv_offset(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs-set-sv-offset: value={}'.format(message['value']), 'count': session['receive_count']})
    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.OFFSET_VALUE, 0, value), 0)


@socketio.on('tcs-set-proportional-gain', namespace='/test')
def tcs_set_proportional_gain(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs-set-proportional-gain: value={}'.format(message['value']), 'count': session['receive_count']})
    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.PROPORTIONAL_GAIN, 0, value), 0)


@socketio.on('tcs-set-integral-gain', namespace='/test')
def tcs_set_integral_gain(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs-set-integral-gain: value={}'.format(message['value']), 'count': session['receive_count']})
    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.INTEGRAL_GAIN, 0, value), 0)


@socketio.on('tcs-set-derivative-gain', namespace='/test')
def tcs_set_derivative_gain(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs-set-derivative-gain: value={}'.format(message['value']), 'count': session['receive_count']})
    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.DERIVATIVE_GAIN, 0, value), 0)


@socketio.on('tcs-set-back-calculation-gain', namespace='/test')
def tcs_set_back_calculation_gain(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs-set-back-calculation-gain: value={}'.format(message['value']), 'count': session['receive_count']})
    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.BACK_CALCULATION_GAIN, 0, value), 0)


@socketio.on('tcs-set-integral-limit', namespace='/test')
def tcs_set_integral_limit(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs-set-integral-limit: value={}'.format(message['value']), 'count': session['receive_count']})
    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.INTEGRAL_LIMIT, 0, value), 0)


@socketio.on('tcs-set-control-limit', namespace='/test')
def tcs_set_control_limit(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs-set-control-limit: value={}'.format(message['value']), 'count': session['receive_count']})
    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.CONTROL_LIMIT, 0, value), 0)


@socketio.on('tcs-set-control-hysteresis', namespace='/test')
def tcs_set_control_hysteresis(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs-set-control-hysteresis: value={}'.format(message['value']), 'count': session['receive_count']})
    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.CONTROL_HYSTERESIS, 0, value), 0)


@socketio.on('tcs-set-sampling-interval', namespace='/test')
def tcs_set_sampling_interval(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs-set-sampling-interval: value={}'.format(message['value']), 'count': session['receive_count']})
    value = int(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.SAMPLING_INTERVAL, value, 0.0), 0)


@socketio.on('tcs-set-weight', namespace='/test')
def tcs_set_weight(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs-set-weight: index={}, value={}'.format(message['index'], message['value']), 'count': session['receive_count']})
    index = int(message['index'])
    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.PROCESS_VALUE_WEIGHT, index, value), 0)


@socketio.on('tcs1-run', namespace='/test')
def tcs1_run(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs1-run: state=' + str(message['state']), 'count': session['receive_count']})
    state = bool(message['state'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.RUN_START if state else TCS1CommandId.RUN_STOP, 0, 0.0), 0)


@socketio.on('tcs1-set-sv', namespace='/test')
def tcs1_set_sv(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs1-set-sv: value={}'.format(message['value']), 'count': session['receive_count']})
    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.SETPOINT_VALUE, 0, value), 0)


@socketio.on('tcs1-set-sv-offset', namespace='/test')
def tcs1_set_sv_offset(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs1-set-sv-offset: value={}'.format(message['value']), 'count': session['receive_count']})
    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.OFFSET_VALUE, 0, value), 0)


@socketio.on('tcs1-set-proportional-gain', namespace='/test')
def tcs1_set_proportional_gain(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs1-set-proportional-gain: value={}'.format(message['value']), 'count': session['receive_count']})
    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.PROPORTIONAL_GAIN, 0, value), 0)


@socketio.on('tcs1-set-integral-gain', namespace='/test')
def tcs1_set_integral_gain(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs1-set-integral-gain: value={}'.format(message['value']), 'count': session['receive_count']})
    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.INTEGRAL_GAIN, 0, value), 0)


@socketio.on('tcs1-set-derivative-gain', namespace='/test')
def tcs1_set_derivative_gain(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs1-set-derivative-gain: value={}'.format(message['value']), 'count': session['receive_count']})
    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.DERIVATIVE_GAIN, 0, value), 0)


@socketio.on('tcs1-set-back-calculation-gain', namespace='/test')
def tcs1_set_back_calculation_gain(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs1-set-back-calculation-gain: value={}'.format(message['value']), 'count': session['receive_count']})
    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.BACK_CALCULATION_GAIN, 0, value), 0)


@socketio.on('tcs1-set-integral-limit', namespace='/test')
def tcs1_set_integral_limit(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs1-set-integral-limit: value={}'.format(message['value']), 'count': session['receive_count']})
    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.INTEGRAL_LIMIT, 0, value), 0)


@socketio.on('tcs1-set-control-limit', namespace='/test')
def tcs1_set_control_limit(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs1-set-control-limit: value={}'.format(message['value']), 'count': session['receive_count']})
    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.CONTROL_LIMIT, 0, value), 0)


@socketio.on('tcs1-set-control-hysteresis', namespace='/test')
def tcs1_set_control_hysteresis(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs1-set-control-hysteresis: value={}'.format(message['value']), 'count': session['receive_count']})
    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.CONTROL_HYSTERESIS, 0, value), 0)


@socketio.on('tcs1-set-sampling-interval', namespace='/test')
def tcs1_set_sampling_interval(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs1-set-sampling-interval: value={}'.format(message['value']), 'count': session['receive_count']})
    value = int(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.SAMPLING_INTERVAL, value, 0.0), 0)


@socketio.on('tcs1-set-weight', namespace='/test')
def tcs1_set_weight(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'tcs1-set-weight: index={}, value={}'.format(message['index'], message['value']), 'count': session['receive_count']})
    index = int(message['index'])
    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.PROCESS_VALUE_WEIGHT, index, value), 0)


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
    emit('my_response', {'data': message['data'], 'count': session['receive_count']}, broadcast=True)


@socketio.on('join', namespace='/test')
def join(message):
    join_room(message['room'])
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'In rooms: ' + ', '.join(rooms()), 'count': session['receive_count']})


@socketio.on('leave', namespace='/test')
def leave(message):
    leave_room(message['room'])
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'In rooms: ' + ', '.join(rooms()), 'count': session['receive_count']})


@socketio.on('close_room', namespace='/test')
def close(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'Room ' + message['room'] + ' is closing.', 'count': session['receive_count']}, room=message['room'])
    close_room(message['room'])


@socketio.on('my_room_event', namespace='/test')
def send_room_message(message):
    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': message['data'], 'count': session['receive_count']}, room=message['room'])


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
