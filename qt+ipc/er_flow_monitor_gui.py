from argparse import ArgumentParser
import sys

from keys_34972a_34901a_relay import Relay

from PyQt5 import QtWidgets

from er_flow_monitor_gui_window import Ui_MainWindow


class MainWindow(QtWidgets.QMainWindow):

    def __init__(self, device):

        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.show()
        self.relay = Relay(device=device)
        self.connect_signals()
        self.relay.start()

    def connect_signals(self):

        self.relay.status.connect(self.update_status)

    def update_status(self, status):

        data = status['keys']
        self.ui.lineEdit_1_1.setText('%.0f' % data.readings[30])
        self.ui.lineEdit_1_2.setText('%.2f' % data.readings[31])


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument('--keys-device', metavar='<keys_device>', default='keys2')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    mainWindow = MainWindow(args.keys_device)
    sys.exit(application.exec_())
