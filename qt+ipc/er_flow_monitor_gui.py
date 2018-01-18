from argparse import ArgumentParser
import sys

from keys_34972a_34901a_relay import Relay

from PyQt5 import QtWidgets

from er_flow_monitor_gui_window import Ui_MainWindow


class MainWindow(QtWidgets.QMainWindow):

    def __init__(self, keys_device):

        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.show()
        self.keys_relay = Relay(device=keys_device)
        self.connect_signals()
        self.keys_relay.start()

    def connect_signals(self):

        self.keys_relay.status.connect(self.update_status)

    def update_status(self, status):

        data = status['keys']
        self.ui.lineEdit_1_1.setText('%.0f' % data.readings[30])
        self.ui.lineEdit_1_2.setText('%.2f' % data.readings[31])


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument('--keys-device', metavar='<keys_device>', default='keys2')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    window = MainWindow(keys_device=args.keys_device)
    sys.exit(application.exec_())
