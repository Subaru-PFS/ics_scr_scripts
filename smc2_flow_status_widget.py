from flexx import ui, event

from ipc_relay import relay

import os, sys
sys.path.append(os.path.abspath('./qt+ipc'))
from scr_sps_tcs_config import config


class SMC2FlowStatusWidget(ui.GroupWidget):

    def init(self):

        self.title = 'Spectrograph Coolant Flow Status'

        with ui.VBox():
            with ui.HBox():
                ui.Label(text='', flex=1)
                ui.Label(text='Flow Rate (&#8467;/m)', style='width: 195px;')
                ui.Label(text='Temperature (&#8451;)', style='width: 195px;')
            with ui.HBox():
                ui.Label(text='Cooler Intake', flex=1)
                self.cooler_intake_flow_rate = ui.LineEdit(text='', disabled=True)
                self.cooler_intake_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Cooler Discharge', flex=1)
                ui.Widget(style='width: 195px;')
                self.cooler_discharge_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Chiller Intake', flex=1)
                self.chiller_intake_flow_rate = ui.LineEdit(text='', disabled=True)
                self.chiller_intake_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='', flex=1)
                ui.Label(text='Pressure (MPa)', style='width: 195px;')
                ui.Label(text='', style='width: 195px;')
            with ui.HBox():
                ui.Label(text='Manifold Intake', flex=1)
                self.manifold_intake_pressure = ui.LineEdit(text='', disabled=True)
                ui.Widget(style='width: 195px;')
            with ui.HBox():
                ui.Label(text='', flex=1)
                ui.Label(text='Flow Rate (&#8467;/m)', style='width: 195px;')
                ui.Label(text='Temperature (&#8451;)', style='width: 195px;')
            with ui.HBox():
                ui.Label(text='Manifold Supply 1', flex=1)
                self.manifold_supply_1_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_supply_1_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Manifold Return 1', flex=1)
                self.manifold_return_1_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_return_1_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Manifold Supply 2', flex=1)
                self.manifold_supply_2_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_supply_2_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Manifold Return 2', flex=1)
                self.manifold_return_2_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_return_2_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Manifold Supply 3', flex=1)
                self.manifold_supply_3_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_supply_3_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Manifold Return 3', flex=1)
                self.manifold_return_3_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_return_3_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Manifold Supply 4', flex=1)
                self.manifold_supply_4_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_supply_4_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Manifold Return 4', flex=1)
                self.manifold_return_4_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_return_4_temperature = ui.LineEdit(text='', disabled=True)

    @relay.connect('keys1_status')  # note that we connect to relay
    def _push_keys1_status(self, *events):

        if not self.session.status:
            return relay.disconnect('keys1_status:' + self.id)
        self.emit('keys1_status', events[-1])

    @relay.connect('keys2_status')  # note that we connect to relay
    def _push_keys2_status(self, *events):

        if not self.session.status:
            return relay.disconnect('keys2_status:' + self.id)
        self.emit('keys2_status', events[-1])

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!keys1_status')
        def _update_keys1_status(self, *events):

            event = events[-1]

            self.cooler_intake_flow_rate.text = '%f' % event.keys1[config.sps.lytron.intake_flow_rate.channel - 1].toFixed(0)
            self.cooler_intake_temperature.text = '%f' % event.keys1[config.sps.lytron.intake_temperature.channel - 1].toFixed(2)
            self.cooler_discharge_temperature.text = '%f' % event.keys1[config.sps.lytron.discharge_temperature.channel - 1].toFixed(2)
            self.chiller_intake_flow_rate.text = '%f' % event.keys1[config.sps.smc.intake_flow_rate.channel - 1].toFixed(0)
            self.chiller_intake_temperature.text = '%f' % event.keys1[config.sps.smc.intake_temperature.channel - 1].toFixed(2)

            self._nevents += 1
            
        @event.connect('!keys2_status')
        def _update_keys2_status(self, *events):

            event = events[-1]

            self.manifold_intake_pressure.text = '%f' % event.keys2[config.sps.manifold.intake_pressure.channel - 1].toFixed(0)
            self.manifold_supply_1_flow_rate.text = '%f' % event.keys2[config.sps.manifold.supply_1_flow_rate.channel - 1].toFixed(0)
            self.manifold_supply_1_temperature.text = '%f' % event.keys2[config.sps.manifold.supply_1_temperature.channel - 1].toFixed(2)
            self.manifold_return_1_flow_rate.text = '%f' % event.keys2[config.sps.manifold.return_1_flow_rate.channel - 1].toFixed(0)
            self.manifold_return_1_temperature.text = '%f' % event.keys2[config.sps.manifold.return_1_temperature.channel - 1].toFixed(2)
            self.manifold_supply_2_flow_rate.text = '%f' % event.keys2[config.sps.manifold.supply_2_flow_rate.channel - 1].toFixed(0)
            self.manifold_supply_2_temperature.text = '%f' % event.keys2[config.sps.manifold.supply_2_temperature.channel - 1].toFixed(2)
            self.manifold_return_2_flow_rate.text = '%f' % event.keys2[config.sps.manifold.return_2_flow_rate.channel - 1].toFixed(0)
            self.manifold_return_2_temperature.text = '%f' % event.keys2[config.sps.manifold.return_2_temperature.channel - 1].toFixed(2)
            self.manifold_supply_3_flow_rate.text = '%f' % event.keys2[config.sps.manifold.supply_3_flow_rate.channel - 1].toFixed(0)
            self.manifold_supply_3_temperature.text = '%f' % event.keys2[config.sps.manifold.supply_3_temperature.channel - 1].toFixed(2)
            self.manifold_return_3_flow_rate.text = '%f' % event.keys2[config.sps.manifold.return_3_flow_rate.channel - 1].toFixed(0)
            self.manifold_return_3_temperature.text = '%f' % event.keys2[config.sps.manifold.return_3_temperature.channel - 1].toFixed(2)
            self.manifold_supply_4_flow_rate.text = '%f' % event.keys2[config.sps.manifold.supply_4_flow_rate.channel - 1].toFixed(0)
            self.manifold_supply_4_temperature.text = '%f' % event.keys2[config.sps.manifold.supply_4_temperature.channel - 1].toFixed(2)
            self.manifold_return_4_flow_rate.text = '%f' % event.keys2[config.sps.manifold.return_4_flow_rate.channel - 1].toFixed(0)
            self.manifold_return_4_temperature.text = '%f' % event.keys2[config.sps.manifold.return_4_temperature.channel - 1].toFixed(2)

            self._nevents += 1
