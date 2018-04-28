from argparse import ArgumentParser
import sys

from PyQt5 import QtWidgets

from scr_flow_control_widget import Ui_Widget
import etn_pdu_relay
import keys_34972a_34901a_relay
from scr_sps_tcs_config import config


class Widget(QtWidgets.QWidget):

    def __init__(self, etn_device, keys_device):

        super().__init__()
        self.ui = Ui_Widget()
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

        self.etn_relay.emit(('set_state', config.scr.smc.supply_valve_direction.channel, 1))
        self.etn_relay.emit(('set_state', config.scr.smc.supply_valve_power.channel, 1))

    def button_0_3_clicked(self):

        self.etn_relay.emit(('set_state', config.scr.smc.supply_valve_direction.channel, 0))
        self.etn_relay.emit(('set_state', config.scr.smc.supply_valve_power.channel, 1))

    def button_1_1_clicked(self):

        self.etn_relay.emit(('set_state', config.scr.smc.return_valve_direction.channel, 1))
        self.etn_relay.emit(('set_state', config.scr.smc.return_valve_power.channel, 1))

    def button_1_3_clicked(self):

        self.etn_relay.emit(('set_state', config.scr.smc.return_valve_direction.channel, 0))
        self.etn_relay.emit(('set_state', config.scr.smc.return_valve_power.channel, 1))

    def update_status(self, status):

        data = status['keys']
        smc_supply_valve_state = self._valve_state(data.readings[config.scr.smc.supply_valve_cw_limit.channel - 1], data.readings[config.scr.smc.supply_valve_ccw_limit.channel - 1])
        smc_return_valve_state = self._valve_state(data.readings[config.scr.smc.return_valve_cw_limit.channel - 1], data.readings[config.scr.smc.return_valve_ccw_limit.channel - 1])
        self.ui.label_0_2.setText(self._valve_state_text[smc_supply_valve_state])
        self.ui.label_0_2.setStyleSheet(self._valve_state_style_sheet[smc_supply_valve_state])
        self.ui.label_1_2.setText(self._valve_state_text[smc_return_valve_state])
        self.ui.label_1_2.setStyleSheet(self._valve_state_style_sheet[smc_return_valve_state])

    _valve_state_text = ('Intermediate', 'Closed', 'Open', 'Error')
    _valve_state_style_sheet = (
        'background-color: rgb(255, 255, 255);',
        'background-color: rgb(255, 255, 0);',
        'background-color: rgb(0, 255, 0);',
        'background-color: rgb(255, 0, 0);'
    )

    @staticmethod
    def _valve_state(v_cw, v_ccw, v_thld=60.0):

        return int(v_cw > v_thld) + 2 * int(v_ccw > v_thld)


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument('--etn-device', metavar='<etn_device>', default='etn1')
    parser.add_argument('--keys-device', metavar='<keys_device>', default='keys1')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    widget = Widget(etn_device=args.etn_device, keys_device=args.keys_device)
    sys.exit(application.exec_())
