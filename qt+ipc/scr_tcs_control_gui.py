from argparse import ArgumentParser
import sys

from PyQt5 import QtWidgets

from scr_tcs_control_widget import Ui_Widget
import scr_tcs_relay
from scr_tcs_ipc import TCSStateId
from scr_sps_tcs_config import config


class Widget(QtWidgets.QWidget):

    def __init__(self, tcs_device):

        super().__init__()
        self.ui = Ui_Widget()
        self.ui.setupUi(self)
        self.show()
        self.tcs_relay = scr_tcs_relay.Relay(device=tcs_device)
        self.connect_signals()
        self.tcs_relay.start()

    def connect_signals(self):

        self.ui.pushButton_run.clicked.connect(self.run_button_clicked)
        self.ui.pushButton_stop.clicked.connect(self.stop_button_clicked)
        self.ui.lineEdit_sv.returnPressed.connect(self.sv_text_changed)
        self.ui.lineEdit_sv_offset.returnPressed.connect(self.sv_offset_text_changed)
        self.ui.lineEdit_proportional_gain.returnPressed.connect(self.proportional_gain_text_changed)
        self.ui.lineEdit_integral_gain.returnPressed.connect(self.integral_gain_text_changed)
        self.ui.lineEdit_derivative_gain.returnPressed.connect(self.derivative_gain_text_changed)
        self.ui.lineEdit_back_calculation_gain.returnPressed.connect(self.back_calculation_gain_text_changed)
        self.ui.lineEdit_integral_limit.returnPressed.connect(self.integral_limit_text_changed)
        self.ui.lineEdit_control_limit.returnPressed.connect(self.control_limit_text_changed)
        self.ui.lineEdit_control_hysteresis.returnPressed.connect(self.hysteresis_text_changed)
        self.ui.lineEdit_sampling_interval.returnPressed.connect(self.sampling_interval_text_changed)

        self.tcs_relay.status.connect(self.update_status)

    def run_button_clicked(self):

        self.tcs_relay.emit(('run_start',))

    def stop_button_clicked(self):

        self.tcs_relay.emit(('run_stop',))
    
    def sv_text_changed(self):

        try:
            value = float(self.ui.lineEdit_sv.text())
            if value < -5 or 25 < value:
                self.ui.lineEdit_sv.setStyleSheet('background-color: rgb(255, 0, 0);')
            else:
                self.ui.lineEdit_sv.setStyleSheet('background-color: rgb(255, 255, 255);')
                self.ui.lineEdit_sv.clearFocus()
                self.tcs_relay.emit(('setpoint_value', value))
        except ValueError:
            self.ui.lineEdit_sv.setStyleSheet('background-color: rgb(255, 0, 0);')
    
    def sv_offset_text_changed(self):

        try:
            value = float(self.ui.lineEdit_sv_offset.text())
            self.ui.lineEdit_sv_offset.setStyleSheet('background-color: rgb(255, 255, 255);')
            self.ui.lineEdit_sv_offset.clearFocus()
            self.tcs_relay.emit(('offset_value', value))
        except ValueError:
            self.ui.lineEdit_sv_offset.setStyleSheet('background-color: rgb(255, 0, 0);')

    def proportional_gain_text_changed(self):

        try:
            value = float(self.ui.lineEdit_proportional_gain.text())
            if value < 0:
                self.ui.lineEdit_proportional_gain.setStyleSheet('background-color: rgb(255, 0, 0);')
            else:
                self.ui.lineEdit_proportional_gain.setStyleSheet('background-color: rgb(255, 255, 255);')
                self.ui.lineEdit_proportional_gain.clearFocus()
                self.tcs_relay.emit(('proportional_gain', value))
        except ValueError:
            self.ui.lineEdit_proportional_gain.setStyleSheet('background-color: rgb(255, 0, 0);')
            
    def integral_gain_text_changed(self):

        try:
            value = float(self.ui.lineEdit_integral_gain.text())
            if value < 0:
                self.ui.lineEdit_integral_gain.setStyleSheet('background-color: rgb(255, 0, 0);')
            else:
                self.ui.lineEdit_integral_gain.setStyleSheet('background-color: rgb(255, 255, 255);')
                self.ui.lineEdit_integral_gain.clearFocus()
                self.tcs_relay.emit(('integral_gain', value))
        except ValueError:
            self.ui.lineEdit_integral_gain.setStyleSheet('background-color: rgb(255, 0, 0);')
            
    def derivative_gain_text_changed(self):

        try:
            value = float(self.ui.lineEdit_derivative_gain.text())
            if value < 0:
                self.ui.lineEdit_derivative_gain.setStyleSheet('background-color: rgb(255, 0, 0);')
            else:
                self.ui.lineEdit_derivative_gain.setStyleSheet('background-color: rgb(255, 255, 255);')
                self.ui.lineEdit_derivative_gain.clearFocus()
                self.tcs_relay.emit(('derivative_gain', value))
        except ValueError:
            self.ui.lineEdit_derivative_gain.setStyleSheet('background-color: rgb(255, 0, 0);')
            
    def back_calculation_gain_text_changed(self):

        try:
            value = float(self.ui.lineEdit_back_calculation_gain.text())
            if value < 0:
                self.ui.lineEdit_back_calculation_gain.setStyleSheet('background-color: rgb(255, 0, 0);')
            else:
                self.ui.lineEdit_back_calculation_gain.setStyleSheet('background-color: rgb(255, 255, 255);')
                self.ui.lineEdit_back_calculation_gain.clearFocus()
                self.tcs_relay.emit(('back_calculation_gain', value))
        except ValueError:
            self.ui.lineEdit_back_calculation_gain.setStyleSheet('background-color: rgb(255, 0, 0);')
            
    def integral_limit_text_changed(self):

        try:
            value = float(self.ui.lineEdit_integral_limit.text())
            if value < 0:
                self.ui.lineEdit_integral_limit.setStyleSheet('background-color: rgb(255, 0, 0);')
            else:
                self.ui.lineEdit_integral_limit.setStyleSheet('background-color: rgb(255, 255, 255);')
                self.ui.lineEdit_integral_limit.clearFocus()
                self.tcs_relay.emit(('integral_limit', value))
        except ValueError:
            self.ui.lineEdit_integral_limit.setStyleSheet('background-color: rgb(255, 0, 0);')
            
    def control_limit_text_changed(self):

        try:
            value = float(self.ui.lineEdit_control_limit.text())
            if value < 0:
                self.ui.lineEdit_control_limit.setStyleSheet('background-color: rgb(255, 0, 0);')
            else:
                self.ui.lineEdit_control_limit.setStyleSheet('background-color: rgb(255, 255, 255);')
                self.ui.lineEdit_control_limit.clearFocus()
                self.tcs_relay.emit(('control_limit', value))
        except ValueError:
            self.ui.lineEdit_control_limit.setStyleSheet('background-color: rgb(255, 0, 0);')
            
    def hysteresis_text_changed(self):

        try:
            value = float(self.ui.lineEdit_control_hysteresis.text())
            if value < 0:
                self.ui.lineEdit_control_hysteresis.setStyleSheet('background-color: rgb(255, 0, 0);')
            else:
                self.ui.lineEdit_control_hysteresis.setStyleSheet('background-color: rgb(255, 255, 255);')
                self.ui.lineEdit_control_hysteresis.clearFocus()
                self.tcs_relay.emit(('control_hysteresis', value))
        except ValueError:
            self.ui.lineEdit_control_hysteresis.setStyleSheet('background-color: rgb(255, 0, 0);')
            
    def sampling_interval_text_changed(self):

        try:
            value = float(self.ui.lineEdit_sampling_interval.text())
            if value < 0:
                self.ui.lineEdit_sampling_interval.setStyleSheet('background-color: rgb(255, 0, 0);')
            else:
                self.ui.lineEdit_sampling_interval.setStyleSheet('background-color: rgb(255, 255, 255);')
                self.ui.lineEdit_sampling_interval.clearFocus()
                self.tcs_relay.emit(('sampling_interval', value))
        except ValueError:
            self.ui.lineEdit_sampling_interval.setStyleSheet('background-color: rgb(255, 0, 0);')
            
    def update_status(self, status):

        data = status['tcs']
        if not self.ui.lineEdit_sv.hasFocus():
            self.ui.lineEdit_sv.setText('%.2f' % data.setpoint_value)
        if not self.ui.lineEdit_sv_offset.hasFocus():
            self.ui.lineEdit_sv_offset.setText('%.2f' % data.offset_value)
        if not self.ui.lineEdit_proportional_gain.hasFocus():
            self.ui.lineEdit_proportional_gain.setText('%f' % data.proportional_gain)
        if not self.ui.lineEdit_integral_gain.hasFocus():
            self.ui.lineEdit_integral_gain.setText('%f' % data.integral_gain)
        if not self.ui.lineEdit_derivative_gain.hasFocus():
            self.ui.lineEdit_derivative_gain.setText('%f' % data.derivative_gain)
        if not self.ui.lineEdit_back_calculation_gain.hasFocus():
            self.ui.lineEdit_back_calculation_gain.setText('%f' % data.back_calculation_gain)
        if not self.ui.lineEdit_integral_limit.hasFocus():
            self.ui.lineEdit_integral_limit.setText('%f' % data.integral_limit)
        if not self.ui.lineEdit_control_limit.hasFocus():
            self.ui.lineEdit_control_limit.setText('%.2f' % data.control_limit)
        if not self.ui.lineEdit_control_hysteresis.hasFocus():
            self.ui.lineEdit_control_hysteresis.setText('%.2f' % data.control_hysteresis)
        if not self.ui.lineEdit_sampling_interval.hasFocus():
            self.ui.lineEdit_sampling_interval.setText('%f' % data.sampling_interval)
        self.ui.lineEdit_pv.setText('%.2f' % data.process_value)
        self.ui.lineEdit_cv.setText('%.2f' % data.control_value)
        self.ui.label_run_state_flag.setStyleSheet('background-color: rgb(0, 255, 0);' \
                if data.system_state == int(TCSStateId.CLOSED_LOOP) else 'background-color: rgb(255, 255, 255);')


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument('--tcs-device', metavar='<tcs_device>', default='tcs')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    widget = Widget(tcs_device=args.tcs_device)
    sys.exit(application.exec_())
