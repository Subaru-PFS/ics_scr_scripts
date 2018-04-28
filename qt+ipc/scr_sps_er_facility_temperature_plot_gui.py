from argparse import ArgumentParser
import sys

from PyQt5 import QtCore, QtWidgets

from scr_sps_er_facility_temperature_plot_widget import Ui_Widget
from keys_34972a_34901a_relay import Relay
from scr_sps_tcs_config import config


class Widget(QtWidgets.QWidget):

    def __init__(self, keys1_device, keys2_device):

        super().__init__()
        self.ui = Ui_Widget()
        self.ui.setupUi(self)
        self.setup_plot()
        self.show()
        self.mutex = QtCore.QMutex()
        self.keys1_relay = Relay(device=keys1_device)
        self.keys2_relay = Relay(device=keys2_device)
        self.connect_signals()
        self.keys1_relay.start()
        self.keys2_relay.start()

    def setup_plot(self):

        self.data_size = 60
        self.ui.plotWidget.grid = True
        self.ui.plotWidget.dateTimeX = True
        self.ui.plotWidget.titleX = 'Time (UTC)'
        self.ui.plotWidget.titleY = 'Temperature (℃)'
        self.ui.plotWidget.legend = 'SCR Cooler Intake'
        self.ui.plotWidget.legend2 = 'SpS Cooler Intake'
        self.ui.plotWidget.legend3 = 'ER Manf Intake'
        self.ui.plotWidget.legend4 = 'ER Manf Return 1'
        self.ui.plotWidget.legend5 = 'ER Manf Return 2'
        self.ui.plotWidget.legend6 = 'ER Manf Return 3'
        self.ui.plotWidget.legend7 = 'ER Manf Return 4'
        self.ui.plotWidget.legend8 = 'ER Manf Return 5'
        
    def connect_signals(self):

        self.keys1_relay.status.connect(self.update_plot_1)
        self.keys2_relay.status.connect(self.update_plot_2)

    def update_plot_1(self, status):

        print('update_plot_1: status = %s' % str(status))
        data = status['keys']

        lock = QtCore.QMutexLocker(self.mutex)

        import datetime
        self.ui.plotWidget.dataX.append(datetime.datetime.utcfromtimestamp(data.timestamp))
        self.ui.plotWidget.dataX = self.ui.plotWidget.dataX[-self.data_size:]
        self.ui.plotWidget.dataX2 = self.ui.plotWidget.dataX
        self.ui.plotWidget.dataY.append(data.readings[config.scr.lytron.intake_temperature.channel - 1])
        self.ui.plotWidget.dataY = self.ui.plotWidget.dataY[-self.data_size:]
        self.ui.plotWidget.dataY2.append(data.readings[config.sps.lytron.intake_temperature.channel - 1])
        self.ui.plotWidget.dataY2 = self.ui.plotWidget.dataY2[-self.data_size:]
        self.ui.plotWidget.plot()

    def update_plot_2(self, status):

        print('update_plot_2: status = %s' % str(status))
        data = status['keys']

        lock = QtCore.QMutexLocker(self.mutex)

        import datetime
        self.ui.plotWidget.dataX3.append(datetime.datetime.utcfromtimestamp(data.timestamp))
        self.ui.plotWidget.dataX3 = self.ui.plotWidget.dataX3[-self.data_size:]
        self.ui.plotWidget.dataX4 = self.ui.plotWidget.dataX3
        self.ui.plotWidget.dataX5 = self.ui.plotWidget.dataX3
        self.ui.plotWidget.dataX6 = self.ui.plotWidget.dataX3
        self.ui.plotWidget.dataX7 = self.ui.plotWidget.dataX3
        self.ui.plotWidget.dataX8 = self.ui.plotWidget.dataX3
        self.ui.plotWidget.dataY3.append(data.readings[config.electronics_rack.manifold.intake_temperature.channel - 1])
        self.ui.plotWidget.dataY3 = self.ui.plotWidget.dataY3[-self.data_size:]
        self.ui.plotWidget.dataY4.append(data.readings[config.electronics_rack.manifold.return_1_temperature.channel - 1])
        self.ui.plotWidget.dataY4 = self.ui.plotWidget.dataY4[-self.data_size:]
        self.ui.plotWidget.dataY5.append(data.readings[config.electronics_rack.manifold.return_2_temperature.channel - 1])
        self.ui.plotWidget.dataY5 = self.ui.plotWidget.dataY5[-self.data_size:]
        self.ui.plotWidget.dataY6.append(data.readings[config.electronics_rack.manifold.return_3_temperature.channel - 1])
        self.ui.plotWidget.dataY6 = self.ui.plotWidget.dataY6[-self.data_size:]
        self.ui.plotWidget.dataY7.append(data.readings[config.electronics_rack.manifold.return_4_temperature.channel - 1])
        self.ui.plotWidget.dataY7 = self.ui.plotWidget.dataY7[-self.data_size:]
        self.ui.plotWidget.dataY8.append(data.readings[config.electronics_rack.manifold.return_5_temperature.channel - 1])
        self.ui.plotWidget.dataY8 = self.ui.plotWidget.dataY8[-self.data_size:]
        self.ui.plotWidget.plot()


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument('--keys1-device', metavar='<keys1_device>', default='keys1')
    parser.add_argument('--keys2-device', metavar='<keys2_device>', default='keys2')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    widget = Widget(keys1_device=args.keys1_device, keys2_device=args.keys2_device)
    sys.exit(application.exec_())
