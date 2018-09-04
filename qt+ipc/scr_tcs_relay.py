from queue import Queue

from scr_tcs_ipc import TCSIPC, TCSCommand, TCSCommandId

from PyQt5 import QtCore


class Relay(QtCore.QThread):

    status = QtCore.pyqtSignal(dict)
    
    def __init__(self, parent=None, device=None):

        super().__init__(parent)
        self._ipc = TCSIPC(device)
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
                    TCSCommand(TCSCommandId.RUN_START, 0, 0.0), 0)
            elif command[0] == 'run_stop':
                print('Relay: run_stop')
                self._ipc.enqueue_command(
                    TCSCommand(TCSCommandId.RUN_STOP, 0, 0.0), 0)
            elif command[0] == 'setpoint_value':
                print('Relay: setpoint_value(%f)' % command[1])
                self._ipc.enqueue_command(
                    TCSCommand(TCSCommandId.SETPOINT_VALUE, 0, command[1]), 0)
            elif command[0] == 'offset_value':
                print('Relay: offset_value(%f)' % command[1])
                self._ipc.enqueue_command(
                    TCSCommand(TCSCommandId.OFFSET_VALUE, 0, command[1]), 0)
            elif command[0] == 'proportional_gain':
                print('Relay: proportional_gain(%f)' % command[1])
                self._ipc.enqueue_command(
                    TCSCommand(TCSCommandId.PROPORTIONAL_GAIN, 0, command[1]), 0)
            elif command[0] == 'integral_gain':
                print('Relay: integral_gain(%f)' % command[1])
                self._ipc.enqueue_command(
                    TCSCommand(TCSCommandId.INTEGRAL_GAIN, 0, command[1]), 0)
            elif command[0] == 'derivative_gain':
                print('Relay: derivative_gain(%f)' % command[1])
                self._ipc.enqueue_command(
                    TCSCommand(TCSCommandId.DERIVATIVE_GAIN, 0, command[1]), 0)
            elif command[0] == 'integral_limit':
                print('Relay: integral_limit(%f)' % command[1])
                self._ipc.enqueue_command(
                    TCSCommand(TCSCommandId.INTEGRAL_LIMIT, 0, command[1]), 0)
            elif command[0] == 'back_calculation_gain':
                print('Relay: back_calculation_gain(%f)' % command[1])
                self._ipc.enqueue_command(
                    TCSCommand(TCSCommandId.BACK_CALCULATION_GAIN, 0, command[1]), 0)
            elif command[0] == 'control_limit':
                print('Relay: control_limit(%f)' % command[1])
                self._ipc.enqueue_command(
                    TCSCommand(TCSCommandId.CONTROL_LIMIT, 0, command[1]), 0)
            elif command[0] == 'control_hysteresis':
                print('Relay: control_hysteresis(%f)' % command[1])
                self._ipc.enqueue_command(
                    TCSCommand(TCSCommandId.CONTROL_HYSTERESIS, 0, command[1]), 0)
            elif command[0] == 'sampling_interval':
                print('Relay: sampling_interval(%d)' % command[1])
                self._ipc.enqueue_command(
                    TCSCommand(TCSCommandId.SAMPLING_INTERVAL, command[1], 0.0), 0)
            elif command[0] == 'process_value_weight':
                print('Relay: process_value_weight(%d,%f)' % (command[1], command[2]))
                self._ipc.enqueue_command(
                    TCSCommand(TCSCommandId.PROCESS_VALUE_WEIGHT, command[1], command[2]), 0)

    def _emit_status(self):

        data = self._ipc.copy_data()
        if self._last_timestamp != data.timestamp:
            print('Relay: timestamp = %d, data = %s' % (data.timestamp, str(data)))
            self._last_timestamp = data.timestamp
            self.status.emit(dict(tcs=data))
            
    def run(self):

        self._cancelled = False
        while not self._cancelled:
            try:
                self._process_command()
            except Exception as e:
                print('Relay: _process_command: %s' % e)
            try:
                self._emit_status()
            except Exception as e:
                print('Relay: _emit_status: %s' % e)
            self.msleep(100)

    def stop(self):

        self._cancelled = True
        self.terminate()

    def emit(self, command):

        self._command_queue.put(command)


if __name__ == '__main__':

    import argparse
    import signal
    import sys

    from PyQt5 import QtWidgets

    parser = argparse.ArgumentParser()
    parser.add_argument('--tcs-device', metavar='<tcs_device>', default='tcs')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)

    relay = Relay(device=args.tcs_device)
    relay.start()

    signal.signal(signal.SIGINT, signal.SIG_DFL)

    sys.exit(application.exec_())
