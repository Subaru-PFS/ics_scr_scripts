from time import clock_gettime, CLOCK_REALTIME
import threading
from std_ctime import timespec
from keys_34972a_34901a_ipc import DAQIPC, DAQCommand, DAQCommandId
try:
    from __main__ import socketio
except ImportError:
    from app import socketio


class DAQRelay(DAQIPC):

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
                socketio.emit(self._device, {'timestamp': data.timestamp.to_dict(), 'data': list(data.readings)})
            socketio.sleep(0.1)

    def start_background_task(self):

        with self._lock:
            if self._thread is None:
                self._thread = socketio.start_background_task(target=self._background_task)
