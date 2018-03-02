from argparse import ArgumentParser
import sys

from PyQt5 import QtWidgets

from smc_hrz_widget import Ui_Widget
from smc_hrz_relay import Relay
from scr_sps_tcs_config import config


class Widget(QtWidgets.QWidget):

    def __init__(self, smc_device, window_title=None):

        super().__init__()
        self.ui = Ui_Widget()
        self.ui.setupUi(self)
        if window_title:
            self.setWindowTitle(window_title)
        self.show()
        self.smc_relay = Relay(device=smc_device)
        self.connect_signals()
        self.smc_relay.start()

    def connect_signals(self):

        self.ui.pushButton_run.clicked.connect(self.run_button_clicked)
        self.ui.pushButton_stop.clicked.connect(self.stop_button_clicked)
        self.ui.lineEdit_sv.returnPressed.connect(self.sv_text_changed)

        self.smc_relay.status.connect(self.update_status)

    def run_button_clicked(self):

        self.smc_relay.emit(('run_start',))

    def stop_button_clicked(self):

        self.smc_relay.emit(('run_stop',))
    
    def sv_text_changed(self):

        try:
            value = float(self.ui.lineEdit_sv.text())
            if value < -5 or 25 < value:
                self.ui.lineEdit_sv.setStyleSheet('background-color: rgb(255, 0, 0);')
            else:
                self.ui.lineEdit_sv.setStyleSheet('background-color: rgb(255, 255, 255);')
                self.ui.lineEdit_sv.clearFocus()
                self.smc_relay.emit(('set_temperature', value))
        except ValueError:
            self.ui.lineEdit_sv.setStyleSheet('background-color: rgb(255, 0, 0);')
    
    def update_status(self, status):

        print('update_status: status = %s' % str(status))
        data = status['smc']

        if not self.ui.lineEdit_sv.hasFocus():
            self.ui.lineEdit_sv.setText('%.1f' % (1e-1 * data.registers[11]))
        self.ui.lineEdit_pv.setText('%.1f' % (1e-1 * data.registers[0]))

        self.ui.lineEdit_discharging_temperature.setText('%.1f' % (1e-1 * data.registers[0]))
        self.ui.label_discharging_flow_rate_unit.setText('(GPM)' if data.registers[4] & (1 << 3) else '(ℓ/m)')
        self.ui.lineEdit_discharging_flow_rate.setText('%.1f' % (1e-1 * data.registers[1]))
        if data.registers[4] & (1 << 4):
            self.ui.label_discharging_pressure_unit.setText('(PSI)')
            self.ui.lineEdit_discharging_pressure.setText('%.0f' % data.registers[2])
        else:
            self.ui.label_discharging_pressure_unit.setText('(MPa)')
            self.ui.lineEdit_discharging_pressure.setText('%.2f' % (1e-2 * data.registers[2]))
        self.ui.lineEdit_set_temperature.setText('%.1f' % (1e-1 * data.registers[11]))

        self.ui.label_status_flag_0.setStyleSheet('background-color: rgb(0, 255, 0);' if data.registers[4] & (1 << 0) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_status_flag_1.setStyleSheet('background-color: rgb(255, 0, 0);' if data.registers[4] & (1 << 1) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_status_flag_2.setStyleSheet('background-color: rgb(255, 255, 0);' if data.registers[4] & (1 << 2) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_status_flag_5.setStyleSheet('background-color: rgb(0, 255, 0);' if data.registers[4] & (1 << 5) else 'background-color: rgb(255, 255, 255);')

        self.ui.label_alarm_flag_0.setStyleSheet('background-color: rgb(255, 0, 0);' if data.registers[5] & (1 << 0) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_1.setStyleSheet('background-color: rgb(255, 0, 0);' if data.registers[5] & (1 << 1) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_2.setStyleSheet('background-color: rgb(255, 0, 0);' if data.registers[5] & (1 << 2) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_3.setStyleSheet('background-color: rgb(255, 0, 0);' if data.registers[5] & (1 << 3) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_4.setStyleSheet('background-color: rgb(255, 0, 0);' if data.registers[5] & (1 << 4) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_5.setStyleSheet('background-color: rgb(255, 255, 0);' if data.registers[5] & (1 << 5) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_6.setStyleSheet('background-color: rgb(255, 255, 0);' if data.registers[5] & (1 << 6) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_7.setStyleSheet('background-color: rgb(255, 0, 0);' if data.registers[5] & (1 << 7) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_8.setStyleSheet('background-color: rgb(255, 0, 0);' if data.registers[5] & (1 << 8) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_10.setStyleSheet('background-color: rgb(255, 255, 0);' if data.registers[5] & (1 << 10) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_11.setStyleSheet('background-color: rgb(255, 0, 0);' if data.registers[5] & (1 << 11) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_12.setStyleSheet('background-color: rgb(255, 255, 0);' if data.registers[5] & (1 << 12) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_13.setStyleSheet('background-color: rgb(255, 0, 0);' if data.registers[5] & (1 << 13) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_14.setStyleSheet('background-color: rgb(255, 0, 0);' if data.registers[5] & (1 << 14) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_15.setStyleSheet('background-color: rgb(255, 0, 0);' if data.registers[5] & (1 << 15) else 'background-color: rgb(255, 255, 255);')

        self.ui.label_alarm_flag_16.setStyleSheet('background-color: rgb(255, 0, 0);' if data.registers[6] & (1 << 0) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_17.setStyleSheet('background-color: rgb(255, 255, 0);' if data.registers[6] & (1 << 1) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_18.setStyleSheet('background-color: rgb(255, 255, 0);' if data.registers[6] & (1 << 2) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_19.setStyleSheet('background-color: rgb(255, 255, 0);' if data.registers[6] & (1 << 3) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_20.setStyleSheet('background-color: rgb(255, 0, 0);' if data.registers[6] & (1 << 4) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_21.setStyleSheet('background-color: rgb(255, 0, 0);' if data.registers[6] & (1 << 5) else 'background-color: rgb(255, 255, 255);')
        self.ui.label_alarm_flag_22.setStyleSheet('background-color: rgb(255, 255, 0);' if data.registers[6] & (1 << 6) else 'background-color: rgb(255, 255, 255);')


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument('--smc-device', metavar='<smc_device>', default='smc1')
    parser.add_argument('--window-title', metavar='<window_title>', default='')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    window_title = args.window_title if args.window_title else None
    widget = Widget(smc_device=args.smc_device, window_title=window_title)
    sys.exit(application.exec_())
