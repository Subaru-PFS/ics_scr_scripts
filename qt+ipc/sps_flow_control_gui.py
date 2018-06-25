from argparse import ArgumentParser
import sys

from PyQt5 import QtWidgets

from sps_flow_control_widget import Ui_Widget
import etn_pdu_relay
import keys_34972a_34901a_relay
from scr_sps_tcs_config import config


class Widget(QtWidgets.QWidget):

    def __init__(self, etn1_device, etn2_device, etn3_device, keys1_device, keys2_device):

        super().__init__()
        self.ui = Ui_Widget()
        self.ui.setupUi(self)
        self.show()
        self.etn1_relay = etn_pdu_relay.Relay(device=etn1_device)
        self.etn2_relay = etn_pdu_relay.Relay(device=etn2_device)
        self.etn3_relay = etn_pdu_relay.Relay(device=etn3_device)
        self.keys1_relay = keys_34972a_34901a_relay.Relay(device=keys1_device)
        self.keys2_relay = keys_34972a_34901a_relay.Relay(device=keys2_device)
        self.connect_signals()
        self.etn1_relay.start()
        self.etn2_relay.start()
        self.etn3_relay.start()
        self.keys1_relay.start()
        self.keys2_relay.start()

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
        self.ui.pushButton_6_1.clicked.connect(self.button_6_1_clicked)
        self.ui.pushButton_6_3.clicked.connect(self.button_6_3_clicked)
        self.ui.pushButton_7_1.clicked.connect(self.button_7_1_clicked)
        self.ui.pushButton_7_3.clicked.connect(self.button_7_3_clicked)

        self.etn3_relay.status.connect(self.update_status_3)
        self.keys1_relay.status.connect(self.update_status_1)
        self.keys2_relay.status.connect(self.update_status_2)

    def button_0_1_clicked(self):

        self.etn3_relay.emit(('set_state', config.sps.smc.supply_valve_power.channel, 1))

    def button_0_3_clicked(self):

        self.etn3_relay.emit(('set_state', config.sps.smc.supply_valve_power.channel, 0))

    def button_1_1_clicked(self):

        self.etn3_relay.emit(('set_state', config.sps.smc.return_valve_power.channel, 1))

    def button_1_3_clicked(self):

        self.etn3_relay.emit(('set_state', config.sps.smc.return_valve_power.channel, 0))

    def button_2_1_clicked(self):

        self.etn1_relay.emit(('set_state', config.sps.manifold.intake_valve_direction.channel, 1))
        self.etn1_relay.emit(('set_state', config.sps.manifold.intake_valve_power.channel, 1))

    def button_2_3_clicked(self):

        self.etn1_relay.emit(('set_state', config.sps.manifold.intake_valve_direction.channel, 0))
        self.etn1_relay.emit(('set_state', config.sps.manifold.intake_valve_power.channel, 1))

    def button_3_1_clicked(self):

        self.etn1_relay.emit(('set_state', config.sps.manifold.output_valve_direction.channel, 1))
        self.etn1_relay.emit(('set_state', config.sps.manifold.output_valve_power.channel, 1))

    def button_3_3_clicked(self):

        self.etn1_relay.emit(('set_state', config.sps.manifold.output_valve_direction.channel, 0))
        self.etn1_relay.emit(('set_state', config.sps.manifold.output_valve_power.channel, 1))

    def button_4_1_clicked(self):

        self.etn2_relay.emit(('set_state', config.sps.manifold.supply_1_valve_direction.channel, 1))
        self.etn2_relay.emit(('set_state', config.sps.manifold.supply_1_valve_power.channel, 1))

    def button_4_3_clicked(self):

        self.etn2_relay.emit(('set_state', config.sps.manifold.supply_1_valve_direction.channel, 0))
        self.etn2_relay.emit(('set_state', config.sps.manifold.supply_1_valve_power.channel, 1))

    def button_5_1_clicked(self):

        self.etn2_relay.emit(('set_state', config.sps.manifold.supply_2_valve_direction.channel, 1))
        self.etn2_relay.emit(('set_state', config.sps.manifold.supply_2_valve_power.channel, 1))

    def button_5_3_clicked(self):

        self.etn2_relay.emit(('set_state', config.sps.manifold.supply_2_valve_direction.channel, 0))
        self.etn2_relay.emit(('set_state', config.sps.manifold.supply_2_valve_power.channel, 1))

    def button_6_1_clicked(self):

        self.etn2_relay.emit(('set_state', config.sps.manifold.supply_3_valve_direction.channel, 1))
        self.etn2_relay.emit(('set_state', config.sps.manifold.supply_3_valve_power.channel, 1))

    def button_6_3_clicked(self):

        self.etn2_relay.emit(('set_state', config.sps.manifold.supply_3_valve_direction.channel, 0))
        self.etn2_relay.emit(('set_state', config.sps.manifold.supply_3_valve_power.channel, 1))

    def button_7_1_clicked(self):

        self.etn2_relay.emit(('set_state', config.sps.manifold.supply_4_valve_direction.channel, 1))
        self.etn2_relay.emit(('set_state', config.sps.manifold.supply_4_valve_power.channel, 1))

    def button_7_3_clicked(self):

        self.etn2_relay.emit(('set_state', config.sps.manifold.supply_4_valve_direction.channel, 0))
        self.etn2_relay.emit(('set_state', config.sps.manifold.supply_4_valve_power.channel, 1))

    def update_status_3(self, status):

        data = status['etn']
        self.ui.label_0_2.setText(self._valve_state_text[data.states[config.sps.smc.supply_valve_power.channel - 1] + 1])
        self.ui.label_0_2.setStyleSheet(self._valve_state_style_sheet[data.states[config.sps.smc.supply_valve_power.channel - 1] + 1])
        self.ui.label_1_2.setText(self._valve_state_text[data.states[config.sps.smc.return_valve_power.channel - 1] + 1])
        self.ui.label_1_2.setStyleSheet(self._valve_state_style_sheet[data.states[config.sps.smc.return_valve_power.channel - 1] + 1])
        
    def update_status_1(self, status):

        data = status['keys']
        intake_valve_state = self._valve_state(data.readings[config.sps.manifold.intake_valve_cw_limit.channel - 1], data.readings[config.sps.manifold.intake_valve_ccw_limit.channel - 1])
        output_valve_state = self._valve_state(data.readings[config.sps.manifold.output_valve_cw_limit.channel - 1], data.readings[config.sps.manifold.output_valve_ccw_limit.channel - 1])
        self.ui.label_2_2.setText(self._3_way_valve_state_text[intake_valve_state])
        self.ui.label_2_2.setStyleSheet(self._valve_state_style_sheet[intake_valve_state])
        self.ui.label_3_2.setText(self._3_way_valve_state_text[output_valve_state])
        self.ui.label_3_2.setStyleSheet(self._valve_state_style_sheet[output_valve_state])

    def update_status_2(self, status):

        data = status['keys']
        supply_1_valve_state = self._valve_state(data.readings[config.sps.manifold.supply_1_valve_cw_limit.channel - 1], data.readings[config.sps.manifold.supply_1_valve_ccw_limit.channel - 1])
        supply_2_valve_state = self._valve_state(data.readings[config.sps.manifold.supply_2_valve_cw_limit.channel - 1], data.readings[config.sps.manifold.supply_2_valve_ccw_limit.channel - 1])
        supply_3_valve_state = self._valve_state(data.readings[config.sps.manifold.supply_3_valve_cw_limit.channel - 1], data.readings[config.sps.manifold.supply_3_valve_ccw_limit.channel - 1])
        supply_4_valve_state = self._valve_state(data.readings[config.sps.manifold.supply_4_valve_cw_limit.channel - 1], data.readings[config.sps.manifold.supply_4_valve_ccw_limit.channel - 1])
        self.ui.label_4_2.setText(self._valve_state_text[supply_1_valve_state])
        self.ui.label_4_2.setStyleSheet(self._valve_state_style_sheet[supply_1_valve_state])
        self.ui.label_5_2.setText(self._valve_state_text[supply_2_valve_state])
        self.ui.label_5_2.setStyleSheet(self._valve_state_style_sheet[supply_2_valve_state])
        self.ui.label_6_2.setText(self._valve_state_text[supply_3_valve_state])
        self.ui.label_6_2.setStyleSheet(self._valve_state_style_sheet[supply_3_valve_state])
        self.ui.label_7_2.setText(self._valve_state_text[supply_4_valve_state])
        self.ui.label_7_2.setStyleSheet(self._valve_state_style_sheet[supply_4_valve_state])

    _valve_state_text = ('Intermediate', 'Closed', 'Open', 'Error')
    _3_way_valve_state_text = ('Intermediate', 'Heat Exchanger', 'Chiller', 'Error')
    _valve_state_style_sheet = (
        'background-color: rgb(255, 255, 255);',
        'background-color: rgb(255, 255, 0);',
        'background-color: rgb(0, 255, 0);',
        'background-color: rgb(255, 0, 0);'
    )
    _nc_valve_state_style_sheet = (
        'background-color: rgb(255, 255, 255);',
        'background-color: rgb(0, 255, 0);',
        'background-color: rgb(255, 255, 0);',
        'background-color: rgb(255, 0, 0);'
    )

    @staticmethod
    def _valve_state(v_cw, v_ccw, v_thld=60.0):

        return int(v_cw > v_thld) + 2 * int(v_ccw > v_thld)


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument('--etn1-device', metavar='<etn1_device>', default='etn1')
    parser.add_argument('--etn2-device', metavar='<etn2_device>', default='etn2')
    parser.add_argument('--etn3-device', metavar='<etn3_device>', default='etn3')
    parser.add_argument('--keys1-device', metavar='<keys1_device>', default='keys1')
    parser.add_argument('--keys2-device', metavar='<keys2_device>', default='keys2')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    widget = Widget(etn1_device=args.etn1_device, etn2_device=args.etn2_device, etn3_device=args.etn3_device, keys1_device=args.keys1_device, keys2_device=args.keys2_device)
    sys.exit(application.exec_())
