from argparse import ArgumentParser
import sys

from PyQt5 import QtWidgets

from sps_flow_monitor_widget import Ui_Widget
from keys_34972a_34901a_relay import Relay
from scr_sps_tcs_config import config


class Widget(QtWidgets.QWidget):

    def __init__(self, keys1_device, keys2_device):

        super().__init__()
        self.ui = Ui_Widget()
        self.ui.setupUi(self)
        self.show()
        self.keys1_relay = Relay(device=keys1_device)
        self.keys2_relay = Relay(device=keys2_device)
        self.connect_signals()
        self.keys1_relay.start()
        self.keys2_relay.start()

    def connect_signals(self):

        self.keys1_relay.status.connect(self.update_status_1)
        self.keys2_relay.status.connect(self.update_status_2)

    def update_status_1(self, status):

        data = status['keys']
        lytron = config['sps']['lytron']
        smc = config['sps']['smc']
        self.ui.lineEdit_1_1.setText('%.0f' % data.readings[lytron['intake_flow_rate']['channel'] - 1])
        self.ui.lineEdit_1_2.setText('%.2f' % data.readings[lytron['intake_temperature']['channel'] - 1])
        self.ui.lineEdit_2_2.setText('%.2f' % data.readings[lytron['discharge_temperature']['channel'] - 1])
        self.ui.lineEdit_3_1.setText('%.0f' % data.readings[smc['intake_flow_rate']['channel'] - 1])
        self.ui.lineEdit_3_2.setText('%.2f' % data.readings[smc['intake_temperature']['channel'] - 1])

    def update_status_2(self, status):

        data = status['keys']
        manifold = config['sps']['manifold']
        self.ui.lineEdit_5_1.setText('%.0f' % data.readings[manifold['intake_pressure']['channel'] - 1])
        self.ui.lineEdit_7_1.setText('%.0f' % data.readings[manifold['supply_1_flow_rate']['channel'] - 1])
        self.ui.lineEdit_7_2.setText('%.2f' % data.readings[manifold['supply_1_temperature']['channel'] - 1])
        self.ui.lineEdit_8_1.setText('%.0f' % data.readings[manifold['return_1_flow_rate']['channel'] - 1])
        self.ui.lineEdit_8_2.setText('%.2f' % data.readings[manifold['return_1_temperature']['channel'] - 1])
        self.ui.lineEdit_9_1.setText('%.0f' % data.readings[manifold['supply_2_flow_rate']['channel'] - 1])
        self.ui.lineEdit_9_2.setText('%.2f' % data.readings[manifold['supply_2_temperature']['channel'] - 1])
        self.ui.lineEdit_10_1.setText('%.0f' % data.readings[manifold['return_2_flow_rate']['channel'] - 1])
        self.ui.lineEdit_10_2.setText('%.2f' % data.readings[manifold['return_2_temperature']['channel'] - 1])
        self.ui.lineEdit_11_1.setText('%.0f' % data.readings[manifold['supply_3_flow_rate']['channel'] - 1])
        self.ui.lineEdit_11_2.setText('%.2f' % data.readings[manifold['supply_3_temperature']['channel'] - 1])
        self.ui.lineEdit_12_1.setText('%.0f' % data.readings[manifold['return_3_flow_rate']['channel'] - 1])
        self.ui.lineEdit_12_2.setText('%.2f' % data.readings[manifold['return_3_temperature']['channel'] - 1])
        self.ui.lineEdit_13_1.setText('%.0f' % data.readings[manifold['supply_4_flow_rate']['channel'] - 1])
        self.ui.lineEdit_13_2.setText('%.2f' % data.readings[manifold['supply_4_temperature']['channel'] - 1])
        self.ui.lineEdit_14_1.setText('%.0f' % data.readings[manifold['return_4_flow_rate']['channel'] - 1])
        self.ui.lineEdit_14_2.setText('%.2f' % data.readings[manifold['return_4_temperature']['channel'] - 1])


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument('--keys1-device', metavar='<keys1_device>', default='keys1')
    parser.add_argument('--keys2-device', metavar='<keys2_device>', default='keys2')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    widget = Widget(keys1_device=args.keys1_device, keys2_device=args.keys2_device)
    sys.exit(application.exec_())
