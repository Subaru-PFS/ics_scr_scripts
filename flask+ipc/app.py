#!/usr/bin/env python
from eventlet import monkey_patch
monkey_patch()
from flask import Flask, render_template
from flask_socketio import SocketIO, emit


app = Flask(__name__)
app.config['SECRET_KEY'] = 'fHkDUGtm5ZrqtIrlDV2X/UslVkj6z0CEe9tbZBR67dxFA/6ChhSYf7rXy6uSExZRvwykvqxutK+Vwz8s'
socketio = SocketIO(app, async_mode='eventlet')


from process_relay import ProcessRelay
from keys_34972a_34901a_relay import DAQRelay, DAQCommand, DAQCommandId
from etn_pdu_relay import PDURelay, PDUCommand, PDUCommandId
from smc_hrz_relay import HRZRelay, HRZCommand, HRZCommandId
from edgetech_htpb_relay import HTPBRelay
from scr_tcs_relay import TCSRelay, TCSCommand, TCSCommandId
from mhs_enu_relay import ENURelay
from scr_tcs1_relay import TCS1Relay, TCS1Command, TCS1CommandId
from scr_rhc_relay import RHCRelay, RHCCommand, RHCCommandId


proc = ProcessRelay()
keys1 = DAQRelay('keys1')
keys2 = DAQRelay('keys2')
keys3 = DAQRelay('keys3')
etn1 = PDURelay('etn1')
etn2 = PDURelay('etn2')
etn3 = PDURelay('etn3')
smc1 = HRZRelay('smc1')
smc2 = HRZRelay('smc2')
htpb1 = HTPBRelay('htpb1')
tcs = TCSRelay('tcs')
enu1 = ENURelay('enu1')
enu2 = ENURelay('enu2')
enu3 = ENURelay('enu3')
enu4 = ENURelay('enu4')
tcs1 = TCS1Relay('tcs1')
rhc = RHCRelay('rhc')


@socketio.on('proc-rc')
def proc_rc(message):

    key = message['key']
    value = bool(message['value'])
    proc.start(key) if value else proc.stop(key)


@socketio.on('keys1-trigger')
def keys1_trigger(message):

    keys1.enqueue_command(DAQCommand(DAQCommandId.TRIGGER, 0))


@socketio.on('keys2-trigger')
def keys2_trigger(message):

    keys2.enqueue_command(DAQCommand(DAQCommandId.TRIGGER, 0))


@socketio.on('keys3-trigger')
def keys3_trigger(message):

    keys3.enqueue_command(DAQCommand(DAQCommandId.TRIGGER, 0))


@socketio.on('etn1-set')
def etn1_set(message):

    index = int(message['index'])
    value = int(message['value'])
    etn1.enqueue_command(PDUCommand(PDUCommandId.SET_STATE, index, value))


@socketio.on('etn2-set')
def etn2_set(message):

    index = int(message['index'])
    value = int(message['value'])
    etn2.enqueue_command(PDUCommand(PDUCommandId.SET_STATE, index, value))


@socketio.on('etn3-set')
def etn3_set(message):

    index = int(message['index'])
    value = int(message['value'])
    etn3.enqueue_command(PDUCommand(PDUCommandId.SET_STATE, index, value))


@socketio.on('smc1-run')
def smc1_run(message):

    value = bool(message['value'])
    smc1.enqueue_command(HRZCommand(HRZCommandId.RUN_START if value else HRZCommandId.RUN_STOP, 0))


@socketio.on('smc1-set-sv')
def smc1_set_sv(message):

    value = float(message['value'])
    smc1.enqueue_command(HRZCommand(HRZCommandId.SET_TEMPERATURE, round(1e1 * value)))


@socketio.on('smc2-run')
def smc2_run(message):

    value = bool(message['value'])
    smc2.enqueue_command(HRZCommand(HRZCommandId.RUN_START if value else HRZCommandId.RUN_STOP, 0))


@socketio.on('smc2-set-sv')
def smc2_set_sv(message):

    value = float(message['value'])
    smc2.enqueue_command(HRZCommand(HRZCommandId.SET_TEMPERATURE, round(1e1 * value)))


@socketio.on('tcs-run')
def tcs_run(message):

    value = bool(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.RUN_START if value else TCSCommandId.RUN_STOP, 0, 0.0))


@socketio.on('tcs-set-sv')
def tcs_set_sv(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.SETPOINT_VALUE, 0, value))


@socketio.on('tcs-set-sv-offset')
def tcs_set_sv_offset(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.OFFSET_VALUE, 0, value))


@socketio.on('tcs-set-proportional-gain')
def tcs_set_proportional_gain(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.PROPORTIONAL_GAIN, 0, value))


@socketio.on('tcs-set-integral-gain')
def tcs_set_integral_gain(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.INTEGRAL_GAIN, 0, value))


@socketio.on('tcs-set-derivative-gain')
def tcs_set_derivative_gain(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.DERIVATIVE_GAIN, 0, value))


@socketio.on('tcs-set-control-lower-limit')
def tcs_set_control_lower_limit(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.CONTROL_LOWER_LIMIT, 0, value))


@socketio.on('tcs-set-integral-limit')
def tcs_set_integral_limit(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.INTEGRAL_LIMIT, 0, value))


@socketio.on('tcs-set-control-upper-limit')
def tcs_set_control_upper_limit(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.CONTROL_UPPER_LIMIT, 0, value))


@socketio.on('tcs-set-error-deadband')
def tcs_set_error_deadband(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.ERROR_DEADBAND, 0, value))


@socketio.on('tcs-set-error-transition-band')
def tcs_set_error_transition_band(message):

    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.ERROR_TRANSITION_BAND, 0, value))


@socketio.on('tcs-set-sampling-interval')
def tcs_set_sampling_interval(message):

    value = int(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.SAMPLING_INTERVAL, value, 0.0))


@socketio.on('tcs-set-weight')
def tcs_set_weight(message):

    index = int(message['index'])
    value = float(message['value'])
    tcs.enqueue_command(TCSCommand(TCSCommandId.PROCESS_VALUE_WEIGHT, index, value))


@socketio.on('tcs1-run')
def tcs1_run(message):

    value = bool(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.RUN_START if value else TCS1CommandId.RUN_STOP, 0, 0.0))


@socketio.on('tcs1-set-sv')
def tcs1_set_sv(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.SETPOINT_VALUE, 0, value))


@socketio.on('tcs1-set-sv-offset')
def tcs1_set_sv_offset(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.OFFSET_VALUE, 0, value))


@socketio.on('tcs1-set-proportional-gain')
def tcs1_set_proportional_gain(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.PROPORTIONAL_GAIN, 0, value))


@socketio.on('tcs1-set-integral-gain')
def tcs1_set_integral_gain(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.INTEGRAL_GAIN, 0, value))


@socketio.on('tcs1-set-derivative-gain')
def tcs1_set_derivative_gain(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.DERIVATIVE_GAIN, 0, value))


@socketio.on('tcs1-set-control-lower-limit')
def tcs1_set_control_lower_limit(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.CONTROL_LOWER_LIMIT, 0, value))


@socketio.on('tcs1-set-integral-limit')
def tcs1_set_integral_limit(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.INTEGRAL_LIMIT, 0, value))


@socketio.on('tcs1-set-control-upper-limit')
def tcs1_set_control_upper_limit(message):

    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.CONTROL_UPPER_LIMIT, 0, value))


@socketio.on('tcs1-set-sampling-interval')
def tcs1_set_sampling_interval(message):

    value = int(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.SAMPLING_INTERVAL, value, 0.0))


@socketio.on('tcs1-set-weight')
def tcs1_set_weight(message):

    index = int(message['index'])
    value = float(message['value'])
    tcs1.enqueue_command(TCS1Command(TCS1CommandId.PROCESS_VALUE_WEIGHT, index, value))


@socketio.on('rhc-run')
def rhc_run(message):

    value = bool(message['value'])
    rhc.enqueue_command(RHCCommand(RHCCommandId.RUN_START if value else RHCCommandId.RUN_STOP, 0.0))


@socketio.on('rhc-dry-air')
def rhc_dry_air(message):

    value = bool(message['value'])
    rhc.enqueue_command(RHCCommand(RHCCommandId.DRY_AIR_ON if value else RHCCommandId.DRY_AIR_OFF, 0.0))


@socketio.on('rhc-set-upper-threshold')
def rhc_set_upper_threshold(message):

    value = float(message['value'])
    rhc.enqueue_command(RHCCommand(RHCCommandId.UPPER_THRESHOLD, value))


@socketio.on('rhc-set-lower-threshold')
def rhc_set_lower_threshold(message):

    value = float(message['value'])
    rhc.enqueue_command(RHCCommand(RHCCommandId.LOWER_THRESHOLD, value))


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
    htpb1.start_background_task()
    tcs.start_background_task()
    enu1.start_background_task()
    enu2.start_background_task()
    enu3.start_background_task()
    enu4.start_background_task()
    tcs1.start_background_task()
    rhc.start_background_task()


@socketio.on('disconnect')
def _disconnect():

    pass


@app.route('/')
@app.route('/main')
def main():
    return render_template('main')


@app.route('/ct')
def ct():
    return render_template('ct')


@app.route('/vac')
def vac():
    return render_template('vac')


@app.route('/at')
def at():
    return render_template('at')


@app.route('/rh')
def rh():
    return render_template('rh')


if __name__ == '__main__':

    import signal
    signal.signal(signal.SIGINT, signal.SIG_DFL)
    socketio.run(app, host='0.0.0.0', port=30000, debug=True)
