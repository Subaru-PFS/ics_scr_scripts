from argparse import ArgumentParser
import sys

from PyQt5 import QtCore, QtWidgets

import er_flow_monitor_gui
import scr_flow_control_gui
import scr_flow_monitor_gui
import scr_flow_rate_pressure_plot_gui
import scr_flow_temperature_plot_gui
import scr_sps_er_facility_flow_rate_plot_gui
import scr_sps_er_facility_temperature_plot_gui
import scr_sps_lytron_flow_rate_plot_gui
import scr_sps_lytron_temperature_plot_gui
import scr_sps_power_control_gui
import scr_tcs_control_gui
import scr_tcs_monitor_gui
import scr_tcs_plot_gui
import smc_hrz_gui
import smc_hrz_plot_gui
import sps_flow_control_gui
import sps_flow_monitor_gui
import sps_flow_rate_pressure_plot_gui
import sps_flow_temperature_plot_gui
from scr_sps_tcs_window import Ui_MainWindow


class MainWindow(QtWidgets.QMainWindow):

    def __init__(self, etn1_device, etn2_device, etn3_device, keys1_device, keys2_device, keys3_device, smc1_device, smc2_device, tcs_device):

        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.er_flow_monitor = er_flow_monitor_gui.Widget(keys_device=keys2_device)
        self.scr_flow_control = scr_flow_control_gui.Widget(etn_device=etn3_device)
        self.scr_flow_monitor = scr_flow_monitor_gui.Widget(keys1_device=keys1_device, keys2_device=keys2_device)
        #self.scr_flow_rate_pressure_plot = scr_flow_rate_pressure_plot_gui.Widget(keys_device=keys2_device)
        #self.scr_flow_temperature_plot = scr_flow_temperature_plot_gui.Widget(smc_device=smc1_device, keys_device=keys2_device)
        self.scr_smc = smc_hrz_gui.Widget(smc_device=smc1_device, window_title='SCR Heat Exchanger Chiller')
        self.scr_smc_plot = smc_hrz_plot_gui.Widget(smc_device=smc1_device, window_title='SCR Heat Exchanger Chiller Plot')
        self.sps_flow_control = sps_flow_control_gui.Widget(etn1_device=etn1_device, etn2_device=etn2_device, etn3_device=etn3_device, keys1_device=keys1_device, keys2_device=keys2_device)
        self.sps_flow_monitor = sps_flow_monitor_gui.Widget(keys1_device=keys1_device, keys2_device=keys2_device)
        #self.sps_flow_rate_pressure_plot = sps_flow_rate_pressure_plot_gui.Widget(keys_device=keys2_device)
        #self.sps_flow_temperature_plot = sps_flow_temperature_plot_gui.Widget(smc_device=smc2_device, keys_device=keys2_device)
        self.sps_smc = smc_hrz_gui.Widget(smc_device=smc2_device, window_title='Spectrograph Chiller')
        self.sps_smc_plot = smc_hrz_plot_gui.Widget(smc_device=smc2_device, window_title='Spectrograph Chiller Plot')
        #self.scr_sps_er_facility_flow_rate_plot = scr_sps_er_facility_flow_rate_plot_gui.Widget(keys1_device=keys1_device, keys2_device=keys2_device)
        #self.scr_sps_er_facility_temperature_plot = scr_sps_er_facility_temperature_plot_gui.Widget(keys1_device=keys1_device, keys2_device=keys2_device)
        #self.scr_sps_lytron_flow_rate_plot = scr_sps_lytron_flow_rate_plot_gui.Widget(keys_device=keys1_device)
        #self.scr_sps_lytron_temperature_plot = scr_sps_lytron_temperature_plot_gui.Widget(keys_device=keys1_device)
        self.scr_sps_power_control = scr_sps_power_control_gui.Widget(etn_device=etn3_device)
        self.scr_tcs_control = scr_tcs_control_gui.Widget(tcs_device=tcs_device)
        self.scr_tcs_monitor = scr_tcs_monitor_gui.Widget(keys_device=keys3_device)
        self.scr_tcs_plot = scr_tcs_plot_gui.Widget(keys_device=keys3_device)
        margin = QtCore.QSize(8, 28)
        self.ui.mdiArea.addSubWindow(self.scr_tcs_monitor).setFixedSize(self.scr_tcs_monitor.size() + margin)
        self.ui.mdiArea.addSubWindow(self.scr_tcs_control).setFixedSize(self.scr_tcs_control.size() + margin)
        self.ui.mdiArea.addSubWindow(self.scr_tcs_plot).setFixedSize(self.scr_tcs_plot.size() + margin)
        self.ui.mdiArea.addSubWindow(self.scr_flow_monitor).setFixedSize(self.scr_flow_monitor.size() + margin)
        self.ui.mdiArea.addSubWindow(self.scr_flow_control).setFixedSize(self.scr_flow_control.size() + margin)
        self.ui.mdiArea.addSubWindow(self.scr_smc).setFixedSize(self.scr_smc.size() + margin)
        self.ui.mdiArea.addSubWindow(self.scr_smc_plot).setFixedSize(self.scr_smc_plot.size() + margin)
        self.ui.mdiArea.addSubWindow(self.sps_flow_monitor).setFixedSize(self.sps_flow_monitor.size() + margin)
        self.ui.mdiArea.addSubWindow(self.sps_flow_control).setFixedSize(self.sps_flow_control.size() + margin)
        self.ui.mdiArea.addSubWindow(self.sps_smc).setFixedSize(self.sps_smc.size() + margin)
        self.ui.mdiArea.addSubWindow(self.sps_smc_plot).setFixedSize(self.sps_smc_plot.size() + margin)
        self.ui.mdiArea.addSubWindow(self.scr_sps_power_control).setFixedSize(self.scr_sps_power_control.size() + margin)
        self.ui.mdiArea.addSubWindow(self.er_flow_monitor).setFixedSize(self.er_flow_monitor.size() + margin)
        #self.ui.mdiArea.addSubWindow(self.scr_flow_rate_pressure_plot).setFixedSize(self.scr_flow_rate_pressure_plot.size() + margin)
        #self.ui.mdiArea.addSubWindow(self.scr_flow_temperature_plot).setFixedSize(self.scr_flow_temperature_plot.size() + margin)
        #self.ui.mdiArea.addSubWindow(self.sps_flow_rate_pressure_plot).setFixedSize(self.sps_flow_rate_pressure_plot.size() + margin)
        #self.ui.mdiArea.addSubWindow(self.sps_flow_temperature_plot).setFixedSize(self.sps_flow_temperature_plot.size() + margin)
        #self.ui.mdiArea.addSubWindow(self.scr_sps_er_facility_flow_rate_plot).setFixedSize(self.scr_sps_er_facility_flow_rate_plot.size() + margin)
        #self.ui.mdiArea.addSubWindow(self.scr_sps_er_facility_temperature_plot).setFixedSize(self.scr_sps_er_facility_temperature_plot.size() + margin)
        #self.ui.mdiArea.addSubWindow(self.scr_sps_lytron_flow_rate_plot).setFixedSize(self.scr_sps_lytron_flow_rate_plot.size() + margin)
        #self.ui.mdiArea.addSubWindow(self.scr_sps_lytron_temperature_plot).setFixedSize(self.scr_sps_lytron_temperature_plot.size() + margin)
        self.show()


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument('--etn1-device', metavar='<etn1_device>', default='etn1')
    parser.add_argument('--etn2-device', metavar='<etn2_device>', default='etn2')
    parser.add_argument('--etn3-device', metavar='<etn3_device>', default='etn3')
    parser.add_argument('--keys1-device', metavar='<keys1_device>', default='keys1')
    parser.add_argument('--keys2-device', metavar='<keys2_device>', default='keys2')
    parser.add_argument('--keys3-device', metavar='<keys3_device>', default='keys3')
    parser.add_argument('--smc1-device', metavar='<smc1_device>', default='smc1')
    parser.add_argument('--smc2-device', metavar='<smc2_device>', default='smc2')
    parser.add_argument('--tcs-device', metavar='<tcs_device>', default='tcs')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    window = MainWindow(
        etn1_device=args.etn1_device,
        etn2_device=args.etn2_device,
        etn3_device=args.etn3_device,
        keys1_device=args.keys1_device,
        keys2_device=args.keys2_device,
        keys3_device=args.keys3_device,
        smc1_device=args.smc1_device,
        smc2_device=args.smc2_device,
        tcs_device=args.tcs_device
    )
    sys.exit(application.exec_())
