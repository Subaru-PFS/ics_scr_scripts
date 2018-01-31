from argparse import ArgumentParser
import sys

from PyQt5 import QtWidgets

from sps_flow_control_widget import Ui_Widget
import etn_pdu_relay
import keys_34972a_34901a_relay
from scr_sps_tcs_config import config


class Widget(QtWidgets.QWidget):

    def __init__(self, etn1_device, etn2_device, keys1_device, keys2_device):

        super().__init__()
        self.ui = Ui_Widget()
        self.ui.setupUi(self)
        self.show()
        self.etn1_relay = etn_pdu_relay.Relay(device=etn1_device)
        self.etn2_relay = etn_pdu_relay.Relay(device=etn2_device)
        self.keys1_relay = keys_34972a_34901a_relay.Relay(device=keys1_device)
        self.keys2_relay = keys_34972a_34901a_relay.Relay(device=keys2_device)
        self.connect_signals()
        self.etn1_relay.start()
        self.etn2_relay.start()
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
        self.ui.pushButton_8_1.clicked.connect(self.button_8_1_clicked)
        self.ui.pushButton_8_3.clicked.connect(self.button_8_3_clicked)
        self.ui.pushButton_9_1.clicked.connect(self.button_9_1_clicked)
        self.ui.pushButton_9_3.clicked.connect(self.button_9_3_clicked)

        self.keys1_relay.status.connect(self.update_status_1)
        self.keys2_relay.status.connect(self.update_status_2)

    def button_0_1_clicked(self):

        self.etn1_relay.emit(('set_state', 3, 1))
        self.etn1_relay.emit(('set_state', 11, 1))

    def button_0_3_clicked(self):

        self.etn1_relay.emit(('set_state', 3, 0))
        self.etn1_relay.emit(('set_state', 11, 1))

    def button_1_1_clicked(self):

        self.etn1_relay.emit(('set_state', 4, 1))
        self.etn1_relay.emit(('set_state', 12, 1))

    def button_1_3_clicked(self):

        self.etn1_relay.emit(('set_state', 4, 0))
        self.etn1_relay.emit(('set_state', 12, 1))

    def button_2_1_clicked(self):

        self.etn1_relay.emit(('set_state', 5, 0)) # close
        self.etn1_relay.emit(('set_state', 13, 1))

    def button_2_3_clicked(self):

        self.etn1_relay.emit(('set_state', 5, 1)) # open
        self.etn1_relay.emit(('set_state', 13, 1))

    def button_3_1_clicked(self):

        self.etn1_relay.emit(('set_state', 6, 0)) # close
        self.etn1_relay.emit(('set_state', 14, 1))

    def button_3_3_clicked(self):

        self.etn1_relay.emit(('set_state', 6, 1)) # open
        self.etn1_relay.emit(('set_state', 14, 1))

    def button_4_1_clicked(self):

        self.etn1_relay.emit(('set_state', 7, 1))
        self.etn1_relay.emit(('set_state', 15, 1))

    def button_4_3_clicked(self):

        self.etn1_relay.emit(('set_state', 7, 0))
        self.etn1_relay.emit(('set_state', 15, 1))

    def button_5_1_clicked(self):

        self.etn1_relay.emit(('set_state', 8, 1))
        self.etn1_relay.emit(('set_state', 16, 1))

    def button_5_3_clicked(self):

        self.etn1_relay.emit(('set_state', 8, 0))
        self.etn1_relay.emit(('set_state', 16, 1))

    def button_6_1_clicked(self):

        self.etn2_relay.emit(('set_state', 1, 1))
        self.etn2_relay.emit(('set_state', 9, 1))

    def button_6_3_clicked(self):

        self.etn2_relay.emit(('set_state', 1, 0))
        self.etn2_relay.emit(('set_state', 9, 1))

    def button_7_1_clicked(self):

        self.etn2_relay.emit(('set_state', 2, 1))
        self.etn2_relay.emit(('set_state', 10, 1))

    def button_7_3_clicked(self):

        self.etn2_relay.emit(('set_state', 2, 0))
        self.etn2_relay.emit(('set_state', 10, 1))

    def button_8_1_clicked(self):

        self.etn2_relay.emit(('set_state', 3, 1))
        self.etn2_relay.emit(('set_state', 11, 1))

    def button_8_3_clicked(self):

        self.etn2_relay.emit(('set_state', 3, 0))
        self.etn2_relay.emit(('set_state', 11, 1))

    def button_9_1_clicked(self):

        self.etn2_relay.emit(('set_state', 4, 1))
        self.etn2_relay.emit(('set_state', 12, 1))

    def button_9_3_clicked(self):

        self.etn2_relay.emit(('set_state', 4, 0))
        self.etn2_relay.emit(('set_state', 12, 1))

    def update_status_1(self, status):

        data = status['keys']
        smc = config['sps']['smc']
        heat_exchanger = config['sps']['heat_exchanger']
        manifold = config['sps']['manifold']
        chiller_supply_valve_state = self._valve_state(data.readings[smc['supply_valve_cw_limit']['channel'] - 1], data.readings[smc['supply_valve_ccw_limit']['channel'] - 1])
        chiller_return_valve_state = self._valve_state(data.readings[smc['return_valve_cw_limit']['channel'] - 1], data.readings[smc['return_valve_ccw_limit']['channel'] - 1])
        heat_exchanger_supply_valve_state = self._valve_state(data.readings[heat_exchanger['supply_valve_cw_limit']['channel'] - 1], data.readings[heat_exchanger['supply_valve_ccw_limit']['channel'] - 1])
        heat_exchanger_return_valve_state = self._valve_state(data.readings[heat_exchanger['return_valve_cw_limit']['channel'] - 1], data.readings[heat_exchanger['return_valve_ccw_limit']['channel'] - 1])
        manifold_intake_valve_state = self._valve_state(data.readings[manifold['intake_valve_cw_limit']['channel'] - 1], data.readings[manifold['intake_valve_ccw_limit']['channel'] - 1])
        manifold_output_valve_state = self._valve_state(data.readings[manifold['output_valve_cw_limit']['channel'] - 1], data.readings[manifold['output_valve_ccw_limit']['channel'] - 1])
        self.ui.lineEdit_0_2.setText(self._valve_state_text[chiller_supply_valve_state])
        self.ui.lineEdit_0_2.setStyleSheet(self._valve_state_style_sheet[chiller_supply_valve_state])
        self.ui.lineEdit_1_2.setText(self._valve_state_text[chiller_return_valve_state])
        self.ui.lineEdit_1_2.setStyleSheet(self._valve_state_style_sheet[chiller_return_valve_state])
        self.ui.lineEdit_2_2.setText(self._valve_state_text[heat_exchanger_supply_valve_state])
        self.ui.lineEdit_2_2.setStyleSheet(self._nc_valve_state_style_sheet[heat_exchanger_supply_valve_state])
        self.ui.lineEdit_3_2.setText(self._valve_state_text[heat_exchanger_return_valve_state])
        self.ui.lineEdit_3_2.setStyleSheet(self._nc_valve_state_style_sheet[heat_exchanger_return_valve_state])
        self.ui.lineEdit_4_2.setText(self._3_way_valve_state_text[manifold_intake_valve_state])
        self.ui.lineEdit_4_2.setStyleSheet(self._valve_state_style_sheet[manifold_intake_valve_state])
        self.ui.lineEdit_5_2.setText(self._3_way_valve_state_text[manifold_output_valve_state])
        self.ui.lineEdit_5_2.setStyleSheet(self._valve_state_style_sheet[manifold_output_valve_state])

    def update_status_2(self, status):

        data = status['keys']
        manifold = config['sps']['manifold']
        manifold_supply_1_valve_state = self._valve_state(data.readings[manifold['supply_1_valve_cw_limit']['channel'] - 1], data.readings[manifold['supply_1_valve_ccw_limit']['channel'] - 1])
        manifold_supply_2_valve_state = self._valve_state(data.readings[manifold['supply_2_valve_cw_limit']['channel'] - 1], data.readings[manifold['supply_2_valve_ccw_limit']['channel'] - 1])
        manifold_supply_3_valve_state = self._valve_state(data.readings[manifold['supply_3_valve_cw_limit']['channel'] - 1], data.readings[manifold['supply_3_valve_ccw_limit']['channel'] - 1])
        manifold_supply_4_valve_state = self._valve_state(data.readings[manifold['supply_4_valve_cw_limit']['channel'] - 1], data.readings[manifold['supply_4_valve_ccw_limit']['channel'] - 1])
        self.ui.lineEdit_6_2.setText(self._valve_state_text[manifold_supply_1_valve_state])
        self.ui.lineEdit_6_2.setStyleSheet(self._valve_state_style_sheet[manifold_supply_1_valve_state])
        self.ui.lineEdit_7_2.setText(self._valve_state_text[manifold_supply_2_valve_state])
        self.ui.lineEdit_7_2.setStyleSheet(self._valve_state_style_sheet[manifold_supply_2_valve_state])
        self.ui.lineEdit_8_2.setText(self._valve_state_text[manifold_supply_3_valve_state])
        self.ui.lineEdit_8_2.setStyleSheet(self._valve_state_style_sheet[manifold_supply_3_valve_state])
        self.ui.lineEdit_9_2.setText(self._valve_state_text[manifold_supply_4_valve_state])
        self.ui.lineEdit_9_2.setStyleSheet(self._valve_state_style_sheet[manifold_supply_4_valve_state])

    _valve_state_text = ('INTERMEDIATE', 'CLOSED', 'OPEN', 'ERROR')
    _3_way_valve_state_text = ('INTERMEDIATE', 'HEAT EXCHANGER', 'CHILLER', 'ERROR')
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
    parser.add_argument('--keys1-device', metavar='<keys1_device>', default='keys1')
    parser.add_argument('--keys2-device', metavar='<keys2_device>', default='keys2')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    widget = Widget(etn1_device=args.etn1_device, etn2_device=args.etn2_device, keys1_device=args.keys1_device, keys2_device=args.keys2_device)
    sys.exit(application.exec_())
