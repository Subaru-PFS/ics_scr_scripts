from argparse import ArgumentParser
import sys

import etn_pdu_relay
import keys_34972a_34901a_relay

from PyQt5 import QtWidgets

from scr_flow_control_gui_window import Ui_MainWindow


class MainWindow(QtWidgets.QMainWindow):

    def __init__(self, etn_device, keys_device):

        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.show()
        self.etn_relay = etn_pdu_relay.Relay(device=etn_device)
        self.keys_relay = keys_34972a_34901a_relay.Relay(device=keys_device)
        self.connect_signals()
        self.etn_relay.start()
        self.keys_relay.start()

    def connect_signals(self):

        self.ui.pushButton_0_1.clicked.connect(self.button_0_1_clicked)
        self.ui.pushButton_0_3.clicked.connect(self.button_0_3_clicked)
        self.ui.pushButton_1_1.clicked.connect(self.button_1_1_clicked)
        self.ui.pushButton_1_3.clicked.connect(self.button_1_3_clicked)

        self.keys_relay.status.connect(self.update_status)

    def button_0_1_clicked(self):

        self.etn_relay.emit(('set_state', 1, 1))
        self.etn_relay.emit(('set_state', 9, 1))

    def button_0_3_clicked(self):

        self.etn_relay.emit(('set_state', 1, 0))
        self.etn_relay.emit(('set_state', 9, 1))

    def button_1_1_clicked(self):

        self.etn_relay.emit(('set_state', 2, 1))
        self.etn_relay.emit(('set_state', 10, 1))

    def button_1_3_clicked(self):

        self.etn_relay.emit(('set_state', 2, 0))
        self.etn_relay.emit(('set_state', 10, 1))

    def update_status(self, status):

        data = status['keys']
        threshold = 60.0
        stateText = ('', 'CLOSED', 'OPEN', 'ERROR')
        stateStyleSheet = ('background-color: rgb(255, 255, 255);', 'background-color: rgb(255, 255, 0);', 'background-color: rgb(0, 255, 0);', 'background-color: rgb(255, 0, 0);')
        chillerSupplyValveState = 2 * (data.readings[42 - 1] > threshold) + (data.readings[41 - 1] > threshold)
        chillerReturnValveState = 2 * (data.readings[44 - 1] > threshold) + (data.readings[43 - 1] > threshold)
        self.ui.lineEdit_0_2.setText(stateText[chillerSupplyValveState])
        self.ui.lineEdit_0_2.setStyleSheet(stateStyleSheet[chillerSupplyValveState])
        self.ui.lineEdit_1_2.setText(stateText[chillerReturnValveState])
        self.ui.lineEdit_1_2.setStyleSheet(stateStyleSheet[chillerReturnValveState])


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument('--etn-device', metavar='<etn_device>', default='etn1')
    parser.add_argument('--keys-device', metavar='<keys_device>', default='keys1')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    mainWindow = MainWindow(args.etn_device, args.keys_device)
    sys.exit(application.exec_())
