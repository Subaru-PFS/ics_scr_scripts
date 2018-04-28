from argparse import ArgumentParser
import sys

from PyQt5 import QtWidgets

from scr_tcs_monitor_widget import Ui_Widget
import keys_34972a_34901a_relay
from scr_sps_tcs_config import config


class Widget(QtWidgets.QWidget):

    def __init__(self, keys_device):

        super().__init__()
        self.ui = Ui_Widget()
        self.ui.setupUi(self)
        self.show()
        self.keys_relay = keys_34972a_34901a_relay.Relay(device=keys_device)
        self.connect_signals()
        self.keys_relay.start()

    def connect_signals(self):

        self.keys_relay.status.connect(self.update_status)

    def update_status(self, status):

        data = status['keys']
        self.ui.lineEdit_thermometer_1.setText('%.2f' % data.readings[config.scr.thermometer_1.channel - 1])
        self.ui.lineEdit_thermometer_2.setText('%.2f' % data.readings[config.scr.thermometer_2.channel - 1])
        self.ui.lineEdit_thermometer_3.setText('%.2f' % data.readings[config.scr.thermometer_3.channel - 1])
        self.ui.lineEdit_thermometer_4.setText('%.2f' % data.readings[config.scr.thermometer_4.channel - 1])
        self.ui.lineEdit_thermometer_5.setText('%.2f' % data.readings[config.scr.thermometer_5.channel - 1])
        self.ui.lineEdit_thermometer_6.setText('%.2f' % data.readings[config.scr.thermometer_6.channel - 1])
        self.ui.lineEdit_thermometer_7.setText('%.2f' % data.readings[config.scr.thermometer_7.channel - 1])
        self.ui.lineEdit_thermometer_8.setText('%.2f' % data.readings[config.scr.thermometer_8.channel - 1])
        self.ui.lineEdit_thermometer_9.setText('%.2f' % data.readings[config.scr.thermometer_9.channel - 1])
        self.ui.lineEdit_thermometer_10.setText('%.2f' % data.readings[config.scr.thermometer_10.channel - 1])


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument('--keys-device', metavar='<keys_device>', default='keys3')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    widget = Widget(keys_device=args.keys_device)
    sys.exit(application.exec_())
