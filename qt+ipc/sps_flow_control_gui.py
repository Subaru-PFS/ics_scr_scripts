from argparse import ArgumentParser
import sys

from etn_pdu_relay import Relay

from PyQt5 import QtWidgets

from sps_flow_control_gui_window import Ui_MainWindow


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
        self.ui.pushButton_2_1.clicked.connect(self.button_2_1_clicked)
        self.ui.pushButton_2_3.clicked.connect(self.button_2_3_clicked)
        self.ui.pushButton_3_1.clicked.connect(self.button_3_1_clicked)
        self.ui.pushButton_3_3.clicked.connect(self.button_3_3_clicked)
        self.ui.pushButton_4_1.clicked.connect(self.button_4_1_clicked)
        self.ui.pushButton_4_3.clicked.connect(self.button_4_3_clicked)
        self.ui.pushButton_5_1.clicked.connect(self.button_5_1_clicked)
        self.ui.pushButton_5_3.clicked.connect(self.button_5_3_clicked)

        self.relay.status.connect(self.update_status)

    def button_0_1_clicked(self):

        self.relay.emit(('set_state', 3, 1))
        self.relay.emit(('set_state', 11, 1))

    def button_0_3_clicked(self):

        self.relay.emit(('set_state', 3, 0))
        self.relay.emit(('set_state', 11, 1))

    def button_1_1_clicked(self):

        self.relay.emit(('set_state', 4, 1))
        self.relay.emit(('set_state', 12, 1))

    def button_1_3_clicked(self):

        self.relay.emit(('set_state', 4, 0))
        self.relay.emit(('set_state', 12, 1))

    def button_2_1_clicked(self):

        self.relay.emit(('set_state', 5, 1))
        self.relay.emit(('set_state', 13, 1))

    def button_2_3_clicked(self):

        self.relay.emit(('set_state', 5, 0))
        self.relay.emit(('set_state', 13, 1))

    def button_3_1_clicked(self):

        self.relay.emit(('set_state', 6, 1))
        self.relay.emit(('set_state', 14, 1))

    def button_3_3_clicked(self):

        self.relay.emit(('set_state', 6, 0))
        self.relay.emit(('set_state', 14, 1))

    def button_4_1_clicked(self):

        self.relay.emit(('set_state', 7, 1))
        self.relay.emit(('set_state', 15, 1))

    def button_4_3_clicked(self):

        self.relay.emit(('set_state', 7, 0))
        self.relay.emit(('set_state', 15, 1))

    def button_5_1_clicked(self):

        self.relay.emit(('set_state', 8, 1))
        self.relay.emit(('set_state', 16, 1))

    def button_5_3_clicked(self):

        self.relay.emit(('set_state', 8, 0))
        self.relay.emit(('set_state', 16, 1))

    def update_status(self, status):

        data = status['etn']
        self.ui.lineEdit_0_2.setText('OPEN' if data.states[2] else 'CLOSED')
        self.ui.lineEdit_0_2.setStyleSheet('background-color: rgb(0, 255, 0);' if data.states[2] else 'background-color: rgb(255, 0, 0);')
        self.ui.lineEdit_1_2.setText('OPEN' if data.states[3] else 'CLOSED')
        self.ui.lineEdit_1_2.setStyleSheet('background-color: rgb(0, 255, 0);' if data.states[3] else 'background-color: rgb(255, 0, 0);')
        self.ui.lineEdit_2_2.setText('OPEN' if data.states[4] else 'CLOSED')
        self.ui.lineEdit_2_2.setStyleSheet('background-color: rgb(0, 255, 0);' if data.states[4] else 'background-color: rgb(255, 0, 0);')
        self.ui.lineEdit_3_2.setText('OPEN' if data.states[5] else 'CLOSED')
        self.ui.lineEdit_3_2.setStyleSheet('background-color: rgb(0, 255, 0);' if data.states[5] else 'background-color: rgb(255, 0, 0);')
        self.ui.lineEdit_4_2.setText('CHILLER' if data.states[6] else 'HEAT EXCHANGER')
        self.ui.lineEdit_4_2.setStyleSheet('background-color: rgb(0, 255, 0);' if data.states[6] else 'background-color: rgb(255, 255, 0);')
        self.ui.lineEdit_5_2.setText('CHILLER' if data.states[7] else 'HEAT EXCHANGER')
        self.ui.lineEdit_5_2.setStyleSheet('background-color: rgb(0, 255, 0);' if data.states[7] else 'background-color: rgb(255, 255, 0);')


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument('--etn-device', metavar='<etn_device>', default='etn1')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    mainWindow = MainWindow(args.etn_device)
    sys.exit(application.exec_())
