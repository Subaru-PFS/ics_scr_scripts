from argparse import ArgumentParser
import sys

from PyQt5 import QtWidgets

from scr_tcs_plot_widget import Ui_Widget
from keys_34972a_34901a_relay import Relay
from scr_sps_tcs_config import config


class Widget(QtWidgets.QWidget):

    def __init__(self, keys_device):

        super().__init__()
        self.ui = Ui_Widget()
        self.ui.setupUi(self)
        self.setup_plot()
        self.show()
        self.keys_relay = Relay(device=keys_device)
        self.connect_signals()
        self.keys_relay.start()

    def setup_plot(self):

        self.data_size = 60
        self.ui.plotWidget.grid = True
        self.ui.plotWidget.dateTimeX = True
        self.ui.plotWidget.titleX = 'Time (UTC)'
        self.ui.plotWidget.titleY = 'Temperature (℃)'
        self.ui.plotWidget.legend = 'TC 1'
        self.ui.plotWidget.legend2 = 'TC 2'
        self.ui.plotWidget.legend3 = 'TC 3'
        self.ui.plotWidget.legend4 = 'TC 4'
        self.ui.plotWidget.legend5 = 'TC 5'
        self.ui.plotWidget.legend6 = 'TC 6'
        self.ui.plotWidget.legend7 = 'TC 7'
        self.ui.plotWidget.legend8 = 'TC 8'
        self.ui.plotWidget.legend9 = 'TC 9'
        self.ui.plotWidget.legend10 = 'TC 10'
        self.ui.plotWidget.legend11 = 'TC 11'
        self.ui.plotWidget.legend12 = 'TC 12'
        self.ui.plotWidget.legend13 = 'TC 13'
        self.ui.plotWidget.legend14 = 'TC 14'
        self.ui.plotWidget.legend15 = 'TC 15'
        self.ui.plotWidget.legend16 = 'TC 16'
        self.ui.plotWidget.legend17 = 'TC 17'
        self.ui.plotWidget.legend18 = 'TC 18'
        self.ui.plotWidget.legend19 = 'TC 19'
        self.ui.plotWidget.legend20 = 'TC 20'
        
    def connect_signals(self):

        self.keys_relay.status.connect(self.update_plot)

    def update_plot(self, status):

        data = status['keys']

        import datetime
        self.ui.plotWidget.dataX.append(datetime.datetime.utcfromtimestamp(data.timestamp))
        self.ui.plotWidget.dataX = self.ui.plotWidget.dataX[-self.data_size:]
        self.ui.plotWidget.dataY.append(data.readings[config.scr.thermometer_1.channel - 1])
        self.ui.plotWidget.dataY = self.ui.plotWidget.dataY[-self.data_size:]
        self.ui.plotWidget.dataY2.append(data.readings[config.scr.thermometer_2.channel - 1])
        self.ui.plotWidget.dataY2 = self.ui.plotWidget.dataY2[-self.data_size:]
        self.ui.plotWidget.dataY3.append(data.readings[config.scr.thermometer_3.channel - 1])
        self.ui.plotWidget.dataY3 = self.ui.plotWidget.dataY3[-self.data_size:]
        self.ui.plotWidget.dataY4.append(data.readings[config.scr.thermometer_4.channel - 1])
        self.ui.plotWidget.dataY4 = self.ui.plotWidget.dataY4[-self.data_size:]
        self.ui.plotWidget.dataY5.append(data.readings[config.scr.thermometer_5.channel - 1])
        self.ui.plotWidget.dataY5 = self.ui.plotWidget.dataY5[-self.data_size:]
        self.ui.plotWidget.dataY6.append(data.readings[config.scr.thermometer_6.channel - 1])
        self.ui.plotWidget.dataY6 = self.ui.plotWidget.dataY6[-self.data_size:]
        self.ui.plotWidget.dataY7.append(data.readings[config.scr.thermometer_7.channel - 1])
        self.ui.plotWidget.dataY7 = self.ui.plotWidget.dataY7[-self.data_size:]
        self.ui.plotWidget.dataY8.append(data.readings[config.scr.thermometer_8.channel - 1])
        self.ui.plotWidget.dataY8 = self.ui.plotWidget.dataY8[-self.data_size:]
        self.ui.plotWidget.dataY9.append(data.readings[config.scr.thermometer_9.channel - 1])
        self.ui.plotWidget.dataY9 = self.ui.plotWidget.dataY9[-self.data_size:]
        self.ui.plotWidget.dataY10.append(data.readings[config.scr.thermometer_10.channel - 1])
        self.ui.plotWidget.dataY10 = self.ui.plotWidget.dataY10[-self.data_size:]
        self.ui.plotWidget.dataY11.append(data.readings[config.scr.thermometer_11.channel - 1])
        self.ui.plotWidget.dataY11 = self.ui.plotWidget.dataY11[-self.data_size:]
        self.ui.plotWidget.dataY12.append(data.readings[config.scr.thermometer_12.channel - 1])
        self.ui.plotWidget.dataY12 = self.ui.plotWidget.dataY12[-self.data_size:]
        self.ui.plotWidget.dataY13.append(data.readings[config.scr.thermometer_13.channel - 1])
        self.ui.plotWidget.dataY13 = self.ui.plotWidget.dataY13[-self.data_size:]
        self.ui.plotWidget.dataY14.append(data.readings[config.scr.thermometer_14.channel - 1])
        self.ui.plotWidget.dataY14 = self.ui.plotWidget.dataY14[-self.data_size:]
        self.ui.plotWidget.dataY15.append(data.readings[config.scr.thermometer_15.channel - 1])
        self.ui.plotWidget.dataY15 = self.ui.plotWidget.dataY15[-self.data_size:]
        self.ui.plotWidget.dataY16.append(data.readings[config.scr.thermometer_16.channel - 1])
        self.ui.plotWidget.dataY16 = self.ui.plotWidget.dataY16[-self.data_size:]
        self.ui.plotWidget.dataY17.append(data.readings[config.scr.thermometer_17.channel - 1])
        self.ui.plotWidget.dataY17 = self.ui.plotWidget.dataY17[-self.data_size:]
        self.ui.plotWidget.dataY18.append(data.readings[config.scr.thermometer_18.channel - 1])
        self.ui.plotWidget.dataY18 = self.ui.plotWidget.dataY18[-self.data_size:]
        self.ui.plotWidget.dataY19.append(data.readings[config.scr.thermometer_19.channel - 1])
        self.ui.plotWidget.dataY19 = self.ui.plotWidget.dataY19[-self.data_size:]
        self.ui.plotWidget.dataY20.append(data.readings[config.scr.thermometer_20.channel - 1])
        self.ui.plotWidget.dataY20 = self.ui.plotWidget.dataY20[-self.data_size:]
        self.ui.plotWidget.plot()


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument('--keys-device', metavar='<keys_device>', default='keys3')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    widget = Widget(keys_device=args.keys_device)
    sys.exit(application.exec_())
