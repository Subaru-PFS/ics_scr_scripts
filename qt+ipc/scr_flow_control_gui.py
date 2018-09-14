from argparse import ArgumentParser
import sys

from PyQt5 import QtWidgets

from scr_flow_control_widget import Ui_Widget
from etn_pdu_relay import Relay
from scr_sps_tcs_config import config


class Widget(QtWidgets.QWidget):

    def __init__(self, etn_device):

        super().__init__()
        self.ui = Ui_Widget()
        self.ui.setupUi(self)
        self.show()
        self.etn_relay = Relay(device=etn_device)
        self.connect_signals()
        self.etn_relay.start()

    def connect_signals(self):

        self.ui.pushButton_0_1.clicked.connect(self.button_0_1_clicked)
        self.ui.pushButton_0_3.clicked.connect(self.button_0_3_clicked)
        self.ui.pushButton_1_1.clicked.connect(self.button_1_1_clicked)
        self.ui.pushButton_1_3.clicked.connect(self.button_1_3_clicked)

        self.etn_relay.status.connect(self.update_status)

    def button_0_1_clicked(self):

        self.etn_relay.emit(('set_state', config.scr.smc.supply_valve_power.channel, 1))

    def button_0_3_clicked(self):

        self.etn_relay.emit(('set_state', config.scr.smc.supply_valve_power.channel, 0))

    def button_1_1_clicked(self):

        self.etn_relay.emit(('set_state', config.scr.smc.return_valve_power.channel, 1))

    def button_1_3_clicked(self):

        self.etn_relay.emit(('set_state', config.scr.smc.return_valve_power.channel, 0))

    def update_status(self, status):

        data = status['etn']
        self.ui.label_0_2.setText(self._valve_state_text[data.states[config.scr.smc.supply_valve_power.channel - 1]])
        self.ui.label_0_2.setStyleSheet(self._valve_state_style_sheet[data.states[config.scr.smc.supply_valve_power.channel - 1]])
        self.ui.label_1_2.setText(self._valve_state_text[data.states[config.scr.smc.return_valve_power.channel - 1]])
        self.ui.label_1_2.setStyleSheet(self._valve_state_style_sheet[data.states[config.scr.smc.return_valve_power.channel - 1]])

    _valve_state_text = ('Closed', 'Open')
    _valve_state_style_sheet = (
        'background-color: rgb(255, 255, 0);',
        'background-color: rgb(0, 255, 0);'
    )


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument('--etn-device', metavar='<etn_device>', default='etn2')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    widget = Widget(etn_device=args.etn_device)
    sys.exit(application.exec_())
