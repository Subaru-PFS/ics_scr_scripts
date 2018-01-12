from queue import Queue

from smc_hrz_ipc import HRZIPC, HRZCommand, HRZCommandId

from PyQt5 import QtCore


class Relay(QtCore.QThread):

    status = QtCore.pyqtSignal(dict)
    
    def __init__(self, parent=None, device=None):

        super().__init__(parent)
        self._ipc = HRZIPC(device)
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
                    HRZCommand(HRZCommandId.RUN_START, 0), 0)
            elif command[0] == 'run_stop':
                print('Relay: run_stop')
                self._ipc.enqueue_command(
                    HRZCommand(HRZCommandId.RUN_STOP, 0), 0)
            elif command[0] == 'set_temperature':
                print('Relay: set_temperature(%d)' % round(1e1 * command[1]))
                self._ipc.enqueue_command(
                    HRZCommand(HRZCommandId.SET_TEMPERATURE, round(1e1 * command[1])), 0)

    def _emit_status(self):

        data = self._ipc.copy_data()
        if self._last_timestamp != data.timestamp:
            print('Relay: timestamp = %d, registers = %s' % (data.timestamp, str(data.registers)))
            self._last_timestamp = data.timestamp
            self.status.emit(dict(smc=data))
        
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
    parser.add_argument('--smc-device', metavar='<smc_device>', default='smc1')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)

    relay = Relay(device=args.smc_device)
    relay.start()

    signal.signal(signal.SIGINT, signal.SIG_DFL)

    sys.exit(application.exec_())
