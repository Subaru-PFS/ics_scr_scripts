from argparse import ArgumentParser
import sys

from etn_pdu_relay import Relay

from PyQt5 import QtWidgets

from scr_flow_control_gui_window import Ui_MainWindow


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

        self.ui.pushButton_0_1.clicked.connect(self.button_0_1_clicked)
        self.ui.pushButton_0_3.clicked.connect(self.button_0_3_clicked)
        self.ui.pushButton_1_1.clicked.connect(self.button_1_1_clicked)
        self.ui.pushButton_1_3.clicked.connect(self.button_1_3_clicked)

        self.relay.status.connect(self.update_status)

    def button_0_1_clicked(self):

        self.relay.emit(('set_state', 1, 1))
        self.relay.emit(('set_state', 9, 1))

    def button_0_3_clicked(self):

        self.relay.emit(('set_state', 1, 0))
        self.relay.emit(('set_state', 9, 1))

    def button_1_1_clicked(self):

        self.relay.emit(('set_state', 2, 1))
        self.relay.emit(('set_state', 10, 1))

    def button_1_3_clicked(self):

        self.relay.emit(('set_state', 2, 0))
        self.relay.emit(('set_state', 10, 1))

    def update_status(self, status):

        data = status['etn']
        self.ui.lineEdit_0_2.setText('OPEN' if data.states[0] else 'CLOSED')
        self.ui.lineEdit_0_2.setStyleSheet('background-color: rgb(0, 255, 0);' if data.states[0] else 'background-color: rgb(255, 0, 0);')
        self.ui.lineEdit_1_2.setText('OPEN' if data.states[1] else 'CLOSED')
        self.ui.lineEdit_1_2.setStyleSheet('background-color: rgb(0, 255, 0);' if data.states[1] else 'background-color: rgb(255, 0, 0);')


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument('--etn-device', metavar='<etn_device>', default='etn1')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    mainWindow = MainWindow(args.etn_device)
    sys.exit(application.exec_())
