import threading
from std_ctime import timespec
from smc_hrz_ipc import HRZIPC, HRZCommand, HRZCommandId
try:
    from __main__ import socketio
except ImportError:
    from app import socketio


class HRZRelay(HRZIPC):

    def __init__(self, device=None):

        super().__init__(device)
        self._device = device
        self._timestamp = timespec(0, 0)
        self._thread = None
        self._lock = threading.Lock()

    def _background_task(self):

        while True:
            data = self.ref_data()
            if self._timestamp != data.timestamp:
                self._timestamp.tv_sec = data.timestamp.tv_sec
                self._timestamp.tv_nsec = data.timestamp.tv_nsec
                socketio.emit(self._device, {'device': self._device, 'timestamp': [data.timestamp.tv_sec, data.timestamp.tv_nsec], 'data': [x for x in data.registers]})
            socketio.sleep(0.1)

    def start_background_task(self):

        with self._lock:
            if self._thread is None:
                self._thread = socketio.start_background_task(target=self._background_task)
