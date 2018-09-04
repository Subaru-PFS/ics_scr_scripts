from queue import Queue
from threading import Thread
from time import sleep
import sys
sys.path.append('..')
from keys_34972a_34901a_ipc import DAQIPC


class Relay(Thread):

    def __init__(self, device=None):

        super().__init__()
        self._device = device
        self._ipc = DAQIPC(device)
        self._command_queue = Queue()
        self._last_timestamp = 0
        self._cancelled = False

    def _process_command(self):

        while not self._command_queue.empty():
            command = self._command_queue.get()
            print('Relay: command = %s' % str(command))
            # No command is implemented
        
    def run(self):

        self._cancelled = False
        while not self._cancelled:
            try:
                self._process_command()
            except Exception as e:
                print('Relay: _process_command: %s' % e)
            sleep(0.1)

    def stop(self):

        self._cancelled = True
        self.terminate()

    def execute(self, command):

        self._command_queue.put(command)

    def status(self, update_only=True):

        status = None
        data = self._ipc.ref_data()
        if self._last_timestamp != data.timestamp or not update_only:
            self._last_timestamp = data.timestamp
            status = {'device': self._device, 'timestamp': data.timestamp, 'data': [x for x in data.readings]}
        return status
