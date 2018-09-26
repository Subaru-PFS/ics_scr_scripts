#!/usr/bin/env python
from flask import Flask, render_template, session, request
from flask_socketio import SocketIO, emit, disconnect

# Set this variable to "threading", "eventlet" or "gevent" to test the
# different async modes, or leave it set to None for the application to choose
# the best option based on installed packages.
async_mode = None

app = Flask(__name__)
app.config['SECRET_KEY'] = 'fHkDUGtm5ZrqtIrlDV2X/UslVkj6z0CEe9tbZBR67dxFA/6ChhSYf7rXy6uSExZRvwykvqxutK+Vwz8s'
socketio = SocketIO(app, async_mode=async_mode)


from process_relay import ProcessRelay
from keys_34972a_34901a_relay import DAQRelay
from etn_pdu_relay import PDURelay, PDUCommand, PDUCommandId
from smc_hrz_relay import HRZRelay, HRZCommand, HRZCommandId
from scr_tcs_relay import TCSRelay, TCSCommand, TCSCommandId
from mhs_enu_relay import ENURelay
from scr_tcs1_relay import TCS1Relay, TCS1Command, TCS1CommandId


proc = ProcessRelay()
keys1 = DAQRelay('keys1')
keys2 = DAQRelay('keys2')
keys3 = DAQRelay('keys3')
etn1 = PDURelay('etn1')
etn2 = PDURelay('etn2')
etn3 = PDURelay('etn3')
smc1 = HRZRelay('smc1')
smc2 = HRZRelay('smc2')
tcs = TCSRelay('tcs')
enu1 = ENURelay('enu1')
enu2 = ENURelay('enu2')
enu3 = ENURelay('enu3')
enu4 = ENURelay('enu4')
tcs1 = TCS1Relay('tcs1')


@socketio.on('proc-rc')
def proc_rc(message):

    key = message['key']
    value = bool(message['value'])
    proc.start(key) if value else proc.stop(key)


@socketio.on('etn1-set')
def etn1_set(message):

    index = int(message['index'])
    value = int(message['value'])
    etn1.enqueue_command(PDUCommand(PDUCommandId.SET_STATE, index, value), 0)


@socketio.on('etn2-set')
def etn2_set(message):

    index = int(message['index'])
    value = int(message['value'])
    etn2.enqueue_command(PDUCommand(PDUCommandId.SET_STATE, index, value), 0)


@socketio.on('etn3-set')
def etn3_set(message):

    index = int(message['index'])
    value = int(message['value'])
    etn3.enqueue_command(PDUCommand(PDUCommandId.SET_STATE, index, value), 0)


@socketio.on('smc1-run')
def smc1_run(message):

    value = bool(message['value'])
    smc1.enqueue_command(HRZCommand(HRZCommandId.RUN_START if value else HRZCommandId.RUN_STOP, 0), 0)


@socketio.on('smc1-set-sv')
def smc1_set_sv(message):

    value = float(message['value'])
    smc1.enqueue_command(HRZCommand(HRZCommandId.SET_TEMPERATURE, round(1e1 * value)), 0)


@socketio.on('smc2-run')
def smc2_run(message):

    value = bool(message['value'])
    smc2.enqueue_command(HRZCommand(HRZCommandId.RUN_START if value else HRZCommandId.RUN_STOP, 0), 0)


@socketio.on('smc2-set-sv')
def smc2_set_sv(message):

    value = float(message['value'])
    smc2.enqueue_command(HRZCommand(HRZCommandId.SET_TEMPERATURE, round(1e1 * value)), 0)


@socketio.on('tcs-run')
def tcs_run(message):

    value = bool(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.RUN_START if value else TCSCommandId.RUN_STOP, 0, 0.0), 0)


@socketio.on('tcs-set-sv')
def tcs_set_sv(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.SETPOINT_VALUE, 0, value), 0)


@socketio.on('tcs-set-sv-offset')
def tcs_set_sv_offset(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.OFFSET_VALUE, 0, value), 0)


@socketio.on('tcs-set-proportional-gain')
def tcs_set_proportional_gain(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.PROPORTIONAL_GAIN, 0, value), 0)


@socketio.on('tcs-set-integral-gain')
def tcs_set_integral_gain(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.INTEGRAL_GAIN, 0, value), 0)


@socketio.on('tcs-set-derivative-gain')
def tcs_set_derivative_gain(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.DERIVATIVE_GAIN, 0, value), 0)


@socketio.on('tcs-set-back-calculation-gain')
def tcs_set_back_calculation_gain(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.BACK_CALCULATION_GAIN, 0, value), 0)


@socketio.on('tcs-set-integral-limit')
def tcs_set_integral_limit(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.INTEGRAL_LIMIT, 0, value), 0)


@socketio.on('tcs-set-control-limit')
def tcs_set_control_limit(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.CONTROL_LIMIT, 0, value), 0)


@socketio.on('tcs-set-control-hysteresis')
def tcs_set_control_hysteresis(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.CONTROL_HYSTERESIS, 0, value), 0)


@socketio.on('tcs-set-sampling-interval')
def tcs_set_sampling_interval(message):

    value = int(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.SAMPLING_INTERVAL, value, 0.0), 0)


@socketio.on('tcs-set-weight')
def tcs_set_weight(message):

    index = int(message['index'])
    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.PROCESS_VALUE_WEIGHT, index, value), 0)


@socketio.on('tcs1-run')
def tcs1_run(message):

    value = bool(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.RUN_START if value else TCS1CommandId.RUN_STOP, 0, 0.0), 0)


@socketio.on('tcs1-set-sv')
def tcs1_set_sv(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.SETPOINT_VALUE, 0, value), 0)


@socketio.on('tcs1-set-sv-offset')
def tcs1_set_sv_offset(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.OFFSET_VALUE, 0, value), 0)


@socketio.on('tcs1-set-proportional-gain')
def tcs1_set_proportional_gain(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.PROPORTIONAL_GAIN, 0, value), 0)


@socketio.on('tcs1-set-integral-gain')
def tcs1_set_integral_gain(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.INTEGRAL_GAIN, 0, value), 0)


@socketio.on('tcs1-set-derivative-gain')
def tcs1_set_derivative_gain(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.DERIVATIVE_GAIN, 0, value), 0)


@socketio.on('tcs1-set-back-calculation-gain')
def tcs1_set_back_calculation_gain(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.BACK_CALCULATION_GAIN, 0, value), 0)


@socketio.on('tcs1-set-integral-limit')
def tcs1_set_integral_limit(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.INTEGRAL_LIMIT, 0, value), 0)


@socketio.on('tcs1-set-control-limit')
def tcs1_set_control_limit(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.CONTROL_LIMIT, 0, value), 0)


@socketio.on('tcs1-set-control-hysteresis')
def tcs1_set_control_hysteresis(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.CONTROL_HYSTERESIS, 0, value), 0)


@socketio.on('tcs1-set-sampling-interval')
def tcs1_set_sampling_interval(message):

    value = int(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.SAMPLING_INTERVAL, value, 0.0), 0)


@socketio.on('tcs1-set-weight')
def tcs1_set_weight(message):

    index = int(message['index'])
    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.PROCESS_VALUE_WEIGHT, index, value), 0)


@app.route('/')
def index():
    return render_template('index.html', async_mode=socketio.async_mode)


@app.route('/dashboard')
def dashboard():
    return render_template('dashboard', async_mode=socketio.async_mode)


@socketio.on('disconnect_request')
def disconnect_request():

    session['receive_count'] = session.get('receive_count', 0) + 1
    emit('my_response', {'data': 'Disconnected!', 'count': session['receive_count']})
    disconnect()


@socketio.on('my_ping')
def my_ping(message):

    ping_time = int(message['ping'])
    emit('my_pong', {'ping': ping_time})


@socketio.on('connect')
def _connect():

    proc.start_background_task()
    keys1.start_background_task()
    keys2.start_background_task()
    keys3.start_background_task()
    etn1.start_background_task()
    etn2.start_background_task()
    etn3.start_background_task()
    smc1.start_background_task()
    smc2.start_background_task()
    tcs.start_background_task()
    enu1.start_background_task()
    enu2.start_background_task()
    enu3.start_background_task()
    enu4.start_background_task()
    tcs1.start_background_task()
    emit('my_response', {'data': 'Connected', 'count': 0})


@socketio.on('disconnect')
def _disconnect():

    print('Client disconnected', request.sid)


if __name__ == '__main__':

    import signal
    signal.signal(signal.SIGINT, signal.SIG_DFL)
    socketio.run(app, host='0.0.0.0', port=30000, debug=True)
