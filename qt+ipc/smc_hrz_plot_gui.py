from argparse import ArgumentParser
import sys

from PyQt5 import QtWidgets

from smc_hrz_plot_widget import Ui_Widget
from smc_hrz_relay import Relay
from scr_sps_tcs_config import config


class Widget(QtWidgets.QWidget):

    def __init__(self, smc_device, window_title=None):

        super().__init__()
        self.ui = Ui_Widget()
        self.ui.setupUi(self)
        if window_title:
            self.setWindowTitle(window_title)
        self.setup_plot()
        self.show()
        self.smc_relay = Relay(device=smc_device)
        self.connect_signals()
        self.smc_relay.start()

    def setup_plot(self):

        self.size = 100
        self.ui.plotWidget.dateTimeX = True
        self.ui.plotWidget.titleX = 'Time (UTC)'
        self.ui.plotWidget.titleY = 'Temperature (℃)'
        self.ui.plotWidget.legend = 'SV'
        self.ui.plotWidget.legend2 = 'PV'
        self.ui.plotWidget.lineWidth2 = 1.0
        self.ui.plotWidget.markerSize2 = 4.0
        
    def connect_signals(self):

        self.smc_relay.status.connect(self.update_plot)

    def update_plot(self, status):

        print('update_plot: status = %s' % str(status))
        data = status['smc']

        import datetime, time
        epoch = datetime.date(1970, 1, 1).toordinal()
        self.ui.plotWidget.dataX.append(epoch + time.time() / 86400.0)
        self.ui.plotWidget.dataX = self.ui.plotWidget.dataX[-self.size:]
        self.ui.plotWidget.dataY.append(1e-1 * data.registers[11])
        self.ui.plotWidget.dataY = self.ui.plotWidget.dataY[-self.size:]
        self.ui.plotWidget.dataY2.append(1e-1 * data.registers[0])
        self.ui.plotWidget.dataY2 = self.ui.plotWidget.dataY2[-self.size:]
        self.ui.plotWidget.plot()


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument('--smc-device', metavar='<smc_device>', default='smc1')
    parser.add_argument('--window-title', metavar='<window_title>', default='')
    args, argv = parser.parse_known_args()
        
    application = QtWidgets.QApplication(sys.argv[:1] + argv)
    window_title = args.window_title if args.window_title else None
    widget = Widget(smc_device=args.smc_device, window_title=window_title)
    sys.exit(application.exec_())
