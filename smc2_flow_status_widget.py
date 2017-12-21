from flexx import ui, event

from ipc_relay import relay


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

    @relay.connect('keysight_info')  # note that we connect to relay
    def _push_info(self, *events):

        if not self.session.status:
            return relay.disconnect('keysight_info:' + self.id)
        self.emit('keysight_info', events[-1])

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!keysight_info')
        def _update_info(self, *events):

            event = events[-1]

            self.cooler_intake_flow_rate.text = '%f' % event.keysight1_data[2]
            self.cooler_intake_temperature.text = '%f' % event.keysight1_data[3].toFixed(2)
            self.chiller_intake_flow_rate.text = '%f' % event.keysight1_data[6]
            self.chiller_intake_temperature.text = '%f' % event.keysight1_data[7].toFixed(2)
            self.manifold_intake_pressure.text = '%f' % event.keysight2_data[5]
            self.manifold_supply_1_flow_rate.text = '%f' % event.keysight2_data[14]
            self.manifold_supply_1_temperature.text = '%f' % event.keysight2_data[15].toFixed(2)
            self.manifold_return_1_flow_rate.text = '%f' % event.keysight2_data[16]
            self.manifold_return_1_temperature.text = '%f' % event.keysight2_data[17].toFixed(2)
            self.manifold_supply_2_flow_rate.text = '%f' % event.keysight2_data[18]
            self.manifold_supply_2_temperature.text = '%f' % event.keysight2_data[19].toFixed(2)
            self.manifold_return_2_flow_rate.text = '%f' % event.keysight2_data[20]
            self.manifold_return_2_temperature.text = '%f' % event.keysight2_data[21].toFixed(2)
            self.manifold_supply_3_flow_rate.text = '%f' % event.keysight2_data[22]
            self.manifold_supply_3_temperature.text = '%f' % event.keysight2_data[23].toFixed(2)
            self.manifold_return_3_flow_rate.text = '%f' % event.keysight2_data[24]
            self.manifold_return_3_temperature.text = '%f' % event.keysight2_data[25].toFixed(2)
            self.manifold_supply_4_flow_rate.text = '%f' % event.keysight2_data[26]
            self.manifold_supply_4_temperature.text = '%f' % event.keysight2_data[27].toFixed(2)
            self.manifold_return_4_flow_rate.text = '%f' % event.keysight2_data[28]
            self.manifold_return_4_temperature.text = '%f' % event.keysight2_data[29].toFixed(2)

            self._nevents += 1
