from time import clock_gettime, CLOCK_REALTIME
import threading
from std_ctime import timespec
from scr_tcs_ipc import TCSIPC, TCSCommand, TCSCommandId
try:
    from __main__ import socketio
except ImportError:
    from app import socketio


class TCSRelay(TCSIPC):

    def __init__(self, device=None):

        super().__init__(device)
        self._device = device
        self._timestamp = self._clock_gettime(CLOCK_REALTIME)
        self._thread = None
        self._lock = threading.Lock()

    @staticmethod
    def _clock_gettime(clk_id):

        _ONE_BILLION = 1000000000

        sec = clock_gettime(clk_id)
        tv_sec = int(sec)
        sec -= tv_sec
        sec *= _ONE_BILLION
        tv_nsec = round(sec)
        if tv_nsec >= _ONE_BILLION:
            tv_nsec -= _ONE_BILLION
            tv_sec += 1
        return timespec(tv_sec, tv_nsec)

    def _background_task(self):

        while True:
            data = self.ref_data()
            if self._timestamp < data.timestamp:
                self._timestamp.tv_sec = data.timestamp.tv_sec
                self._timestamp.tv_nsec = data.timestamp.tv_nsec
                socketio.emit(self._device, {
                    'timestamp': data.timestamp.to_dict(),
                    'process_value': data.process_value,
                    'setpoint_value': data.setpoint_value,
                    'offset_value': data.offset_value,
                    'control_value': data.control_value,
                    'proportional_gain': data.proportional_gain,
                    'integral_gain': data.integral_gain,
                    'derivative_gain': data.derivative_gain,
                    'integral_limit': data.integral_limit,
                    'control_lower_limit': data.control_lower_limit,
                    'control_upper_limit': data.control_upper_limit,
                    'error_deadband': data.error_deadband,
                    'error_transition_band': data.error_transition_band,
                    'sampling_interval': data.sampling_interval,
                    'system_state': data.system_state,
                    'process_value_weights': list(data.process_value_weights)
                })
            socketio.sleep(0.1)

    def start_background_task(self):

        with self._lock:
            if self._thread is None:
                self._thread = socketio.start_background_task(target=self._background_task)
