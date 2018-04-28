from argparse import ArgumentParser
import sys

from PyQt5 import QtCore, QtWidgets

from sps_flow_temperature_plot_widget import Ui_Widget
import smc_hrz_relay
import keys_34972a_34901a_relay
from scr_sps_tcs_config import config


class Widget(QtWidgets.QWidget):

    def __init__(self, smc_device, keys_device):

        super().__init__()
        self.ui = Ui_Widget()
        self.ui.setupUi(self)
        self.setup_plot()
        self.show()
        self.mutex = QtCore.QMutex()
        self.smc_relay = smc_hrz_relay.Relay(device=smc_device)
        self.keys_relay = keys_34972a_34901a_relay.Relay(device=keys_device)
        self.connect_signals()
        self.smc_relay.start()
        self.keys_relay.start()

    def setup_plot(self):

        self.data_size = 60
        self.ui.plotWidget.grid = True
        self.ui.plotWidget.dateTimeX = True
        self.ui.plotWidget.titleX = 'Time (UTC)'
        self.ui.plotWidget.titleY = 'Temperature (℃)'
        self.ui.plotWidget.legend = 'Chiller Discharge'
        self.ui.plotWidget.legend2 = 'Manf Supply 1'
        self.ui.plotWidget.legend3 = 'Manf Return 1'
        self.ui.plotWidget.legend4 = 'Manf Supply 2'
        self.ui.plotWidget.legend5 = 'Manf Return 2'
        self.ui.plotWidget.legend6 = 'Manf Supply 3'
        self.ui.plotWidget.legend7 = 'Manf Return 3'
        self.ui.plotWidget.legend8 = 'Manf Supply 4'
        self.ui.plotWidget.legend9 = 'Manf Return 4'
        
    def connect_signals(self):

        self.smc_relay.status.connect(self.update_plot_1)
        self.keys_relay.status.connect(self.update_plot_2)

    def update_plot_1(self, status):

        print('update_plot_1: status = %s' % str(status))
        data = status['smc']

        lock = QtCore.QMutexLocker(self.mutex)

        import datetime
        self.ui.plotWidget.dataX.append(datetime.datetime.utcfromtimestamp(data.timestamp))
        self.ui.plotWidget.dataX = self.ui.plotWidget.dataX[-self.data_size:]
        self.ui.plotWidget.dataY.append(1e-1 * data.registers[0])
        self.ui.plotWidget.dataY = self.ui.plotWidget.dataY[-self.data_size:]
        self.ui.plotWidget.plot()

    def update_plot_2(self, status):

        print('update_plot_2: status = %s' % str(status))
        data = status['keys']

        lock = QtCore.QMutexLocker(self.mutex)

        import datetime
        self.ui.plotWidget.dataX2.append(datetime.datetime.utcfromtimestamp(data.timestamp))
        self.ui.plotWidget.dataX2 = self.ui.plotWidget.dataX2[-self.data_size:]
        self.ui.plotWidget.dataX3 = self.ui.plotWidget.dataX2
        self.ui.plotWidget.dataX4 = self.ui.plotWidget.dataX2
        self.ui.plotWidget.dataX5 = self.ui.plotWidget.dataX2
        self.ui.plotWidget.dataX6 = self.ui.plotWidget.dataX2
        self.ui.plotWidget.dataX7 = self.ui.plotWidget.dataX2
        self.ui.plotWidget.dataX8 = self.ui.plotWidget.dataX2
        self.ui.plotWidget.dataX9 = self.ui.plotWidget.dataX2
        self.ui.plotWidget.dataY2.append(data.readings[config.sps.manifold.supply_1_temperature.channel - 1])
        self.ui.plotWidget.dataY2 = self.ui.plotWidget.dataY2[-self.data_size:]
        self.ui.plotWidget.dataY3.append(data.readings[config.sps.manifold.return_1_temperature.channel - 1])
        self.ui.plotWidget.dataY3 = self.ui.plotWidget.dataY3[-self.data_size:]
        self.ui.plotWidget.dataY4.append(data.readings[config.sps.manifold.supply_2_temperature.channel - 1])
        self.ui.plotWidget.dataY4 = self.ui.plotWidget.dataY4[-self.data_size:]
        self.ui.plotWidget.dataY5.append(data.readings[config.sps.manifold.return_2_temperature.channel - 1])
        self.ui.plotWidget.dataY5 = self.ui.plotWidget.dataY5[-self.data_size:]
        self.ui.plotWidget.dataY6.append(data.readings[config.sps.manifold.supply_3_temperature.channel - 1])
        self.ui.plotWidget.dataY6 = self.ui.plotWidget.dataY6[-self.data_size:]
        self.ui.plotWidget.dataY7.append(data.readings[config.sps.manifold.return_3_temperature.channel - 1])
        self.ui.plotWidget.dataY7 = self.ui.plotWidget.dataY7[-self.data_size:]
        self.ui.plotWidget.dataY8.append(data.readings[config.sps.manifold.supply_4_temperature.channel - 1])
        self.ui.plotWidget.dataY8 = self.ui.plotWidget.dataY8[-self.data_size:]
        self.ui.plotWidget.dataY9.append(data.readings[config.sps.manifold.return_4_temperature.channel - 1])
        self.ui.plotWidget.dataY9 = self.ui.plotWidget.dataY9[-self.data_size:]
        self.ui.plotWidget.plot()


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument('--smc-device', metavar='<smc_device>', default='smc2')
    parser.add_argument('--keys-device', metavar='<keys_device>', default='keys2')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    widget = Widget(smc_device=args.smc_device, keys_device=args.keys_device)
    sys.exit(application.exec_())
