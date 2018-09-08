from queue import Queue
from threading import Thread
from time import sleep
import sys
sys.path.append('..')
from scr_tcs1_ipc import TCS1IPC, TCS1Command, TCS1CommandId


class Relay(Thread):

    def __init__(self, device=None):

        super().__init__()
        self._device = device
        self._ipc = TCS1IPC(device)
        self._command_queue = Queue()
        self._last_timestamp = 0
        self._cancelled = False

    def _process_command(self):

        while not self._command_queue.empty():
            command = self._command_queue.get()
            print('Relay: command = %s' % str(command))
            if command[0] == 'run_start':
                print('Relay: run_start')
                self._ipc.enqueue_command(
                    TCS1Command(TCS1CommandId.RUN_START, 0, 0.0), 0)
            elif command[0] == 'run_stop':
                print('Relay: run_stop')
                self._ipc.enqueue_command(
                    TCS1Command(TCS1CommandId.RUN_STOP, 0, 0.0), 0)
            elif command[0] == 'setpoint_value':
                print('Relay: setpoint_value(%f)' % command[1])
                self._ipc.enqueue_command(
                    TCS1Command(TCS1CommandId.SETPOINT_VALUE, 0, command[1]), 0)
            elif command[0] == 'offset_value':
                print('Relay: offset_value(%f)' % command[1])
                self._ipc.enqueue_command(
                    TCS1Command(TCS1CommandId.OFFSET_VALUE, 0, command[1]), 0)
            elif command[0] == 'proportional_gain':
                print('Relay: proportional_gain(%f)' % command[1])
                self._ipc.enqueue_command(
                    TCS1Command(TCS1CommandId.PROPORTIONAL_GAIN, 0, command[1]), 0)
            elif command[0] == 'integral_gain':
                print('Relay: integral_gain(%f)' % command[1])
                self._ipc.enqueue_command(
                    TCS1Command(TCS1CommandId.INTEGRAL_GAIN, 0, command[1]), 0)
            elif command[0] == 'derivative_gain':
                print('Relay: derivative_gain(%f)' % command[1])
                self._ipc.enqueue_command(
                    TCS1Command(TCS1CommandId.DERIVATIVE_GAIN, 0, command[1]), 0)
            elif command[0] == 'integral_limit':
                print('Relay: integral_limit(%f)' % command[1])
                self._ipc.enqueue_command(
                    TCS1Command(TCS1CommandId.INTEGRAL_LIMIT, 0, command[1]), 0)
            elif command[0] == 'back_calculation_gain':
                print('Relay: back_calculation_gain(%f)' % command[1])
                self._ipc.enqueue_command(
                    TCS1Command(TCS1CommandId.BACK_CALCULATION_GAIN, 0, command[1]), 0)
            elif command[0] == 'control_limit':
                print('Relay: control_limit(%f)' % command[1])
                self._ipc.enqueue_command(
                    TCS1Command(TCS1CommandId.CONTROL_LIMIT, 0, command[1]), 0)
            elif command[0] == 'control_hysteresis':
                print('Relay: control_hysteresis(%f)' % command[1])
                self._ipc.enqueue_command(
                    TCS1Command(TCS1CommandId.CONTROL_HYSTERESIS, 0, command[1]), 0)
            elif command[0] == 'sampling_interval':
                print('Relay: sampling_interval(%d)' % command[1])
                self._ipc.enqueue_command(
                    TCS1Command(TCS1CommandId.SAMPLING_INTERVAL, command[1], 0.0), 0)
            elif command[0] == 'process_value_weight':
                print('Relay: process_value_weight(%d,%f)' % (command[1], command[2]))
                self._ipc.enqueue_command(
                    TCS1Command(TCS1CommandId.PROCESS_VALUE_WEIGHT, command[1], command[2]), 0)
            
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
            status = {
                'device': self._device,
                'timestamp': data.timestamp,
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
            }
        return status
