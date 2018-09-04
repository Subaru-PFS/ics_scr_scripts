from queue import Queue
from threading import Thread
from time import sleep
import sys
sys.path.append('..')
from etn_pdu_ipc import PDUIPC, PDUCommand, PDUCommandId


class Relay(Thread):

    def __init__(self, device=None):

        super().__init__()
        self._device = device
        self._ipc = PDUIPC(device)
        self._command_queue = Queue()
        self._last_timestamp = 0
        self._cancelled = False

    def _process_command(self):

        while not self._command_queue.empty():
            command = self._command_queue.get()
            print('Relay: command = %s' % str(command))
            if command[0] == 'set_state':
                print('Relay: set_state(%d,%d)' % (command[1], command[2]))
                self._ipc.enqueue_command(
                    PDUCommand(PDUCommandId.SET_STATE, command[1], command[2]), 0)
        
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
            status = {'device': self._device, 'timestamp': data.timestamp, 'data': [x for x in data.states]}
        return status
