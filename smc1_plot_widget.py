from time import time
from flexx import ui, event

# Modifed version of flexx.ui.PlotWidget
from plotwidget2 import PlotWidget2

from ipc_relay import relay


class SMC1PlotWidget(ui.GroupWidget):

    def init(self):

        self.title = 'Heat Exchanger Chiller Plot'

        with ui.VBox():
            self.plot = PlotWidget2(
                style='width: 520px; height: 160px;',
                xdata=[],
                ydata=[],
                y2data=[],
                marker_size=0,
                ylabel='SV',
                y2label='PV',
                sync_props=False
            )
        
    @relay.connect('smc1_status')  # note that we connect to relay
    def _push_smc1_status(self, *events):

        if not self.session.status:
            return relay.disconnect('smc1_status:' + self.id)
        self.emit('smc1_status', events[-1])

    class JS:

        nsamples = 100

        def init(self):

            super().init()
            self.start_time = time()
            self._nevents = 0
            
        @event.connect('!smc1_status')
        def _update_smc1_status(self, *events):

            event = events[-1]

            times = self.plot.xdata.copy()
            times.append(time() - self.start_time)
            times = times[-self.nsamples:]

            self.plot.xdata = times
            temps = self.plot.ydata
            temps.append(event.smc1[11] / 10.0)
            temps = temps[-self.nsamples:]
            self.plot.ydata = temps
            temps = self.plot.y2data
            temps.append(event.smc1[0] / 10.0)
            temps = temps[-self.nsamples:]
            self.plot.y2data = temps

            self._nevents += 1
