from flexx import ui, event

from ipc_relay import relay

import os, sys
sys.path.append(os.path.abspath('./qt+ipc'))
from scr_sps_tcs_config import config


class ERFlowStatusWidget(ui.GroupWidget):

    def init(self):

        self.title = 'Electronics Rack Coolant Flow Status'

        with ui.VBox():
            with ui.HBox():
                ui.Label(text='', flex=1)
                ui.Label(text='Flow Rate (&#8467;/m)', style='width: 195px;')
                ui.Label(text='Temperature (&#8451;)', style='width: 195px;')
            with ui.HBox():
                ui.Label(text='Manifold Intake', flex=1)
                self.manifold_intake_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_intake_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Manifold Return 1', flex=1)
                self.manifold_return_1_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_return_1_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Manifold Return 2', flex=1)
                self.manifold_return_2_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_return_2_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Manifold Return 3', flex=1)
                self.manifold_return_3_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_return_3_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Manifold Return 4', flex=1)
                self.manifold_return_4_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_return_4_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Manifold Return 5', flex=1)
                self.manifold_return_5_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_return_5_temperature = ui.LineEdit(text='', disabled=True)

    @relay.connect('keys2_status')  # note that we connect to relay
    def _push_keys2_status(self, *events):

        if not self.session.status:
            return relay.disconnect('keys2_status:' + self.id)
        self.emit('keys2_status', events[-1])

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!keys2_status')
        def _update_keys2_status(self, *events):

            event = events[-1]

            self.manifold_intake_flow_rate.text = '%f' % event.keys2[config.electronics_rack.manifold.intake_flow_rate.channel - 1].toFixed(0)
            self.manifold_intake_temperature.text = '%f' % event.keys2[config.electronics_rack.manifold.intake_temperature.channel - 1].toFixed(2)
            self.manifold_return_1_flow_rate.text = '%f' % event.keys2[config.electronics_rack.manifold.return_1_flow_rate.channel - 1].toFixed(0)
            self.manifold_return_1_temperature.text = '%f' % event.keys2[config.electronics_rack.manifold.return_1_temperature.channel - 1].toFixed(2)
            self.manifold_return_2_flow_rate.text = '%f' % event.keys2[config.electronics_rack.manifold.return_2_flow_rate.channel - 1].toFixed(0)
            self.manifold_return_2_temperature.text = '%f' % event.keys2[config.electronics_rack.manifold.return_2_temperature.channel - 1].toFixed(2)
            self.manifold_return_3_flow_rate.text = '%f' % event.keys2[config.electronics_rack.manifold.return_3_flow_rate.channel - 1].toFixed(0)
            self.manifold_return_3_temperature.text = '%f' % event.keys2[config.electronics_rack.manifold.return_3_temperature.channel - 1].toFixed(2)
            self.manifold_return_4_flow_rate.text = '%f' % event.keys2[config.electronics_rack.manifold.return_4_flow_rate.channel - 1].toFixed(0)
            self.manifold_return_4_temperature.text = '%f' % event.keys2[config.electronics_rack.manifold.return_4_temperature.channel - 1].toFixed(2)
            self.manifold_return_5_flow_rate.text = '%f' % event.keys2[config.electronics_rack.manifold.return_5_flow_rate.channel - 1].toFixed(0)
            self.manifold_return_5_temperature.text = '%f' % event.keys2[config.electronics_rack.manifold.return_5_temperature.channel - 1].toFixed(2)

            self._nevents += 1
