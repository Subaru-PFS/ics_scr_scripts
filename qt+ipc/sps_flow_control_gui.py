from argparse import ArgumentParser
import sys

import etn_pdu_relay
import keys_34972a_34901a_relay

from PyQt5 import QtWidgets

from sps_flow_control_gui_window import Ui_MainWindow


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
        self.ui.pushButton_2_1.clicked.connect(self.button_2_1_clicked)
        self.ui.pushButton_2_3.clicked.connect(self.button_2_3_clicked)
        self.ui.pushButton_3_1.clicked.connect(self.button_3_1_clicked)
        self.ui.pushButton_3_3.clicked.connect(self.button_3_3_clicked)
        self.ui.pushButton_4_1.clicked.connect(self.button_4_1_clicked)
        self.ui.pushButton_4_3.clicked.connect(self.button_4_3_clicked)
        self.ui.pushButton_5_1.clicked.connect(self.button_5_1_clicked)
        self.ui.pushButton_5_3.clicked.connect(self.button_5_3_clicked)

        self.keys_relay.status.connect(self.update_status)

    def button_0_1_clicked(self):

        self.etn_relay.emit(('set_state', 3, 1))
        self.etn_relay.emit(('set_state', 11, 1))

    def button_0_3_clicked(self):

        self.etn_relay.emit(('set_state', 3, 0))
        self.etn_relay.emit(('set_state', 11, 1))

    def button_1_1_clicked(self):

        self.etn_relay.emit(('set_state', 4, 1))
        self.etn_relay.emit(('set_state', 12, 1))

    def button_1_3_clicked(self):

        self.etn_relay.emit(('set_state', 4, 0))
        self.etn_relay.emit(('set_state', 12, 1))

    def button_2_1_clicked(self):

        self.etn_relay.emit(('set_state', 5, 1))
        self.etn_relay.emit(('set_state', 13, 1))

    def button_2_3_clicked(self):

        self.etn_relay.emit(('set_state', 5, 0))
        self.etn_relay.emit(('set_state', 13, 1))

    def button_3_1_clicked(self):

        self.etn_relay.emit(('set_state', 6, 1))
        self.etn_relay.emit(('set_state', 14, 1))

    def button_3_3_clicked(self):

        self.etn_relay.emit(('set_state', 6, 0))
        self.etn_relay.emit(('set_state', 14, 1))

    def button_4_1_clicked(self):

        self.etn_relay.emit(('set_state', 7, 1))
        self.etn_relay.emit(('set_state', 15, 1))

    def button_4_3_clicked(self):

        self.etn_relay.emit(('set_state', 7, 0))
        self.etn_relay.emit(('set_state', 15, 1))

    def button_5_1_clicked(self):

        self.etn_relay.emit(('set_state', 8, 1))
        self.etn_relay.emit(('set_state', 16, 1))

    def button_5_3_clicked(self):

        self.etn_relay.emit(('set_state', 8, 0))
        self.etn_relay.emit(('set_state', 16, 1))

    def update_status(self, status):

        data = status['keys']
        threshold = 60.0
        stateText = ('', 'CLOSED', 'OPEN', 'ERROR')
        state3Text = ('', 'HEAT EXCHANGER', 'CHILLER', 'ERROR')
        stateStyleSheet = ('background-color: rgb(255, 255, 255);', 'background-color: rgb(255, 255, 0);', 'background-color: rgb(0, 255, 0);', 'background-color: rgb(255, 0, 0);')
        chillerSupplyValveState = 2 * (data.readings[46 - 1] > threshold) + (data.readings[45 - 1] > threshold)
        chillerReturnValveState = 2 * (data.readings[48 - 1] > threshold) + (data.readings[47 - 1] > threshold)
        heatExchangerSupplyValveState = 2 * (data.readings[50 - 1] > threshold) + (data.readings[49 - 1] > threshold)
        heatExchangerReturnValveState = 2 * (data.readings[52 - 1] > threshold) + (data.readings[51 - 1] > threshold)
        manifoldIntakeValveState = 2 * (data.readings[54 - 1] > threshold) + (data.readings[53 - 1] > threshold)
        manifoldOutputValveState = 2 * (data.readings[56 - 1] > threshold) + (data.readings[55 - 1] > threshold)
        self.ui.lineEdit_0_2.setText(stateText[chillerSupplyValveState])
        self.ui.lineEdit_0_2.setStyleSheet(stateStyleSheet[chillerSupplyValveState])
        self.ui.lineEdit_1_2.setText(stateText[chillerReturnValveState])
        self.ui.lineEdit_1_2.setStyleSheet(stateStyleSheet[chillerReturnValveState])
        self.ui.lineEdit_2_2.setText(stateText[heatExchangerSupplyValveState])
        self.ui.lineEdit_2_2.setStyleSheet(stateStyleSheet[heatExchangerSupplyValveState])
        self.ui.lineEdit_3_2.setText(stateText[heatExchangerReturnValveState])
        self.ui.lineEdit_3_2.setStyleSheet(stateStyleSheet[heatExchangerReturnValveState])
        self.ui.lineEdit_4_2.setText(state3Text[manifoldIntakeValveState])
        self.ui.lineEdit_4_2.setStyleSheet(stateStyleSheet[manifoldIntakeValveState])
        self.ui.lineEdit_5_2.setText(state3Text[manifoldOutputValveState])
        self.ui.lineEdit_5_2.setStyleSheet(stateStyleSheet[manifoldOutputValveState])


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument('--etn-device', metavar='<etn_device>', default='etn1')
    parser.add_argument('--keys-device', metavar='<keys_device>', default='keys1')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    mainWindow = MainWindow(args.etn_device, args.keys_device)
    sys.exit(application.exec_())
