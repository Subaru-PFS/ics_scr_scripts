#!/usr/bin/env python
from threading import Lock
from flask import Flask, render_template, session, request
from flask_socketio import SocketIO, emit, disconnect

# Set this variable to "threading", "eventlet" or "gevent" to test the
# different async modes, or leave it set to None for the application to choose
# the best option based on installed packages.
async_mode = None

app = Flask(__name__)
app.config['SECRET_KEY'] = 'fHkDUGtm5ZrqtIrlDV2X/UslVkj6z0CEe9tbZBR67dxFA/6ChhSYf7rXy6uSExZRvwykvqxutK+Vwz8s'
socketio = SocketIO(app, async_mode=async_mode)
thread = None
thread_lock = Lock()


from keys_34972a_34901a_ipcx import DAQIPCx
from etn_pdu_ipcx import PDUIPCx, PDUCommand, PDUCommandId
from smc_hrz_ipcx import HRZIPCx, HRZCommand, HRZCommandId
from scr_tcs_ipcx import TCSIPCx, TCSCommand, TCSCommandId
from mhs_enu_ipcx import ENUIPCx
from scr_tcs1_ipcx import TCS1IPCx, TCS1Command, TCS1CommandId


keys1 = DAQIPCx('keys1')
keys2 = DAQIPCx('keys2')
keys3 = DAQIPCx('keys3')
etn1 = PDUIPCx('etn1')
etn2 = PDUIPCx('etn2')
etn3 = PDUIPCx('etn3')
smc1 = HRZIPCx('smc1')
smc2 = HRZIPCx('smc2')
tcs = TCSIPCx('tcs')
enu1 = ENUIPCx('enu1')
enu2 = ENUIPCx('enu2')
enu3 = ENUIPCx('enu3')
enu4 = ENUIPCx('enu4')
tcs1 = TCS1IPCx('tcs1')


def background_thread():
    """Example of how to send server generated events to clients."""

    while True:
        socketio.sleep(0.1)

        data = keys1.copy_data()
        if data is not None:
            socketio.emit('keys1', data, namespace='/test')
        data = keys2.copy_data()
        if data is not None:
            socketio.emit('keys2', data, namespace='/test')
        data = keys3.copy_data()
        if data is not None:
            socketio.emit('keys3', data, namespace='/test')

        data = etn1.copy_data()
        if data is not None:
            socketio.emit('etn1', data, namespace='/test')
        data = etn2.copy_data()
        if data is not None:
            socketio.emit('etn2', data, namespace='/test')
        data = etn3.copy_data()
        if data is not None:
            socketio.emit('etn3', data, namespace='/test')

        data = smc1.copy_data()
        if data is not None:
            socketio.emit('smc1', data, namespace='/test')
        data = smc2.copy_data()
        if data is not None:
            socketio.emit('smc2', data, namespace='/test')
        
        data = tcs.copy_data()
        if data is not None:
            socketio.emit('tcs', data, namespace='/test')

        data = enu1.copy_data()
        if data is not None:
            socketio.emit('enu1', data, namespace='/test')
        data = enu2.copy_data()
        if data is not None:
            socketio.emit('enu2', data, namespace='/test')
        data = enu3.copy_data()
        if data is not None:
            socketio.emit('enu3', data, namespace='/test')
        data = enu4.copy_data()
        if data is not None:
            socketio.emit('enu4', data, namespace='/test')

        data = tcs1.copy_data()
        if data is not None:
            socketio.emit('tcs1', data, namespace='/test')


@socketio.on('etn1-set', namespace='/test')
def etn1_set(message):

    index = int(message['index'])
    value = int(message['value'])
    etn1.enqueue_command(PDUCommand(PDUCommandId.SET_STATE, index, value), 0)


@socketio.on('etn2-set', namespace='/test')
def etn2_set(message):

    index = int(message['index'])
    value = int(message['value'])
    etn2.enqueue_command(PDUCommand(PDUCommandId.SET_STATE, index, value), 0)


@socketio.on('etn3-set', namespace='/test')
def etn3_set(message):

    index = int(message['index'])
    value = int(message['value'])
    etn3.enqueue_command(PDUCommand(PDUCommandId.SET_STATE, index, value), 0)


@socketio.on('smc1-run', namespace='/test')
def smc1_run(message):

    value = bool(message['value'])
    smc1.enqueue_command(HRZCommand(HRZCommandId.RUN_START if value else HRZCommandId.RUN_STOP, 0), 0)


@socketio.on('smc1-set-sv', namespace='/test')
def smc1_set_sv(message):

    value = float(message['value'])
    smc1.enqueue_command(HRZCommand(HRZCommandId.SET_TEMPERATURE, round(1e1 * value)), 0)


@socketio.on('smc2-run', namespace='/test')
def smc2_run(message):

    value = bool(message['value'])
    smc2.enqueue_command(HRZCommand(HRZCommandId.RUN_START if value else HRZCommandId.RUN_STOP, 0), 0)


@socketio.on('smc2-set-sv', namespace='/test')
def smc2_set_sv(message):

    value = float(message['value'])
    smc2.enqueue_command(HRZCommand(HRZCommandId.SET_TEMPERATURE, round(1e1 * value)), 0)


@socketio.on('tcs-run', namespace='/test')
def tcs_run(message):

    value = bool(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.RUN_START if value else TCSCommandId.RUN_STOP, 0, 0.0), 0)


@socketio.on('tcs-set-sv', namespace='/test')
def tcs_set_sv(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.SETPOINT_VALUE, 0, value), 0)


@socketio.on('tcs-set-sv-offset', namespace='/test')
def tcs_set_sv_offset(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.OFFSET_VALUE, 0, value), 0)


@socketio.on('tcs-set-proportional-gain', namespace='/test')
def tcs_set_proportional_gain(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.PROPORTIONAL_GAIN, 0, value), 0)


@socketio.on('tcs-set-integral-gain', namespace='/test')
def tcs_set_integral_gain(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.INTEGRAL_GAIN, 0, value), 0)


@socketio.on('tcs-set-derivative-gain', namespace='/test')
def tcs_set_derivative_gain(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.DERIVATIVE_GAIN, 0, value), 0)


@socketio.on('tcs-set-back-calculation-gain', namespace='/test')
def tcs_set_back_calculation_gain(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.BACK_CALCULATION_GAIN, 0, value), 0)


@socketio.on('tcs-set-integral-limit', namespace='/test')
def tcs_set_integral_limit(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.INTEGRAL_LIMIT, 0, value), 0)


@socketio.on('tcs-set-control-limit', namespace='/test')
def tcs_set_control_limit(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.CONTROL_LIMIT, 0, value), 0)


@socketio.on('tcs-set-control-hysteresis', namespace='/test')
def tcs_set_control_hysteresis(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.CONTROL_HYSTERESIS, 0, value), 0)


@socketio.on('tcs-set-sampling-interval', namespace='/test')
def tcs_set_sampling_interval(message):

    value = int(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.SAMPLING_INTERVAL, value, 0.0), 0)


@socketio.on('tcs-set-weight', namespace='/test')
def tcs_set_weight(message):

    index = int(message['index'])
    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.PROCESS_VALUE_WEIGHT, index, value), 0)


@socketio.on('tcs1-run', namespace='/test')
def tcs1_run(message):

    value = bool(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.RUN_START if value else TCS1CommandId.RUN_STOP, 0, 0.0), 0)


@socketio.on('tcs1-set-sv', namespace='/test')
def tcs1_set_sv(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.SETPOINT_VALUE, 0, value), 0)


@socketio.on('tcs1-set-sv-offset', namespace='/test')
def tcs1_set_sv_offset(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.OFFSET_VALUE, 0, value), 0)


@socketio.on('tcs1-set-proportional-gain', namespace='/test')
def tcs1_set_proportional_gain(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.PROPORTIONAL_GAIN, 0, value), 0)


@socketio.on('tcs1-set-integral-gain', namespace='/test')
def tcs1_set_integral_gain(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.INTEGRAL_GAIN, 0, value), 0)


@socketio.on('tcs1-set-derivative-gain', namespace='/test')
def tcs1_set_derivative_gain(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.DERIVATIVE_GAIN, 0, value), 0)


@socketio.on('tcs1-set-back-calculation-gain', namespace='/test')
def tcs1_set_back_calculation_gain(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.BACK_CALCULATION_GAIN, 0, value), 0)


@socketio.on('tcs1-set-integral-limit', namespace='/test')
def tcs1_set_integral_limit(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.INTEGRAL_LIMIT, 0, value), 0)


@socketio.on('tcs1-set-control-limit', namespace='/test')
def tcs1_set_control_limit(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.CONTROL_LIMIT, 0, value), 0)


@socketio.on('tcs1-set-control-hysteresis', namespace='/test')
def tcs1_set_control_hysteresis(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.CONTROL_HYSTERESIS, 0, value), 0)


@socketio.on('tcs1-set-sampling-interval', namespace='/test')
def tcs1_set_sampling_interval(message):

    value = int(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.SAMPLING_INTERVAL, value, 0.0), 0)


@socketio.on('tcs1-set-weight', namespace='/test')
def tcs1_set_weight(message):

    index = int(message['index'])
    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.PROCESS_VALUE_WEIGHT, index, value), 0)


@app.route('/')
def index():
    return render_template('index.html', async_mode=socketio.async_mode)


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
    socketio.run(app, host='0.0.0.0', port=30000, debug=True)
