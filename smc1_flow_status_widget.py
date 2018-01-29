from flexx import ui, event

from ipc_relay import relay


class SMC1FlowStatusWidget(ui.GroupWidget):

    def init(self):

        self.title = 'Heat Exchanger Coolant Flow Status'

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

    @relay.connect('keys_info')  # note that we connect to relay
    def _push_info(self, *events):

        if not self.session.status:
            return relay.disconnect('keys_info:' + self.id)
        self.emit('keys_info', events[-1])

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!keys_info')
        def _update_info(self, *events):

            event = events[-1]

            self.cooler_intake_flow_rate.text = '%f' % event.keys1[0]
            self.cooler_intake_temperature.text = '%f' % event.keys1[1].toFixed(2)
            self.cooler_discharge_temperature.text = '%f' % event.keys1[2].toFixed(2)
            self.chiller_intake_flow_rate.text = '%f' % event.keys1[3]
            self.chiller_intake_temperature.text = '%f' % event.keys1[4].toFixed(2)
            self.manifold_intake_pressure.text = '%f' % event.keys2[0]
            self.manifold_intake_flow_rate.text = '%f' % event.keys2[1]
            self.manifold_intake_temperature.text = '%f' % event.keys2[2].toFixed(2)
            self.manifold_return_1_flow_rate.text = '%f' % event.keys2[3]
            self.manifold_return_1_temperature.text = '%f' % event.keys2[4].toFixed(2)
            self.manifold_return_2_flow_rate.text = '%f' % event.keys2[5]
            self.manifold_return_2_temperature.text = '%f' % event.keys2[6].toFixed(2)
            self.manifold_return_3_flow_rate.text = '%f' % event.keys2[7]
            self.manifold_return_3_temperature.text = '%f' % event.keys2[8].toFixed(2)
            self.manifold_return_4_flow_rate.text = '%f' % event.keys2[9]
            self.manifold_return_4_temperature.text = '%f' % event.keys2[10].toFixed(2)

            self._nevents += 1
