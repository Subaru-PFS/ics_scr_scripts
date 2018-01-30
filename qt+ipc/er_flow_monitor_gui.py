from argparse import ArgumentParser
import sys

from PyQt5 import QtWidgets

from er_flow_monitor_widget import Ui_Widget
from keys_34972a_34901a_relay import Relay
from scr_sps_tcs_config import config


class Widget(QtWidgets.QWidget):

    def __init__(self, keys_device):

        super().__init__()
        self.ui = Ui_Widget()
        self.ui.setupUi(self)
        self.show()
        self.keys_relay = Relay(device=keys_device)
        self.connect_signals()
        self.keys_relay.start()

    def connect_signals(self):

        self.keys_relay.status.connect(self.update_status)

    def update_status(self, status):

        data = status['keys']
        self.ui.lineEdit_1_1.setText('%.0f' % data.readings[28])
        self.ui.lineEdit_1_2.setText('%.2f' % data.readings[29])
        self.ui.lineEdit_2_1.setText('%.0f' % data.readings[30])
        self.ui.lineEdit_2_2.setText('%.2f' % data.readings[31])
        self.ui.lineEdit_3_1.setText('%.0f' % data.readings[32])
        self.ui.lineEdit_3_2.setText('%.2f' % data.readings[33])
        self.ui.lineEdit_4_1.setText('%.0f' % data.readings[34])
        self.ui.lineEdit_4_2.setText('%.2f' % data.readings[35])
        self.ui.lineEdit_5_1.setText('%.0f' % data.readings[36])
        self.ui.lineEdit_5_2.setText('%.2f' % data.readings[37])
        self.ui.lineEdit_6_1.setText('%.0f' % data.readings[38])
        self.ui.lineEdit_6_2.setText('%.2f' % data.readings[39])


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument('--keys-device', metavar='<keys_device>', default='keys2')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    widget = Widget(keys_device=args.keys_device)
    sys.exit(application.exec_())
