from flexx import ui, event

from ipc_relay import relay


class ProcessStatusWidget(ui.GroupWidget):

    def init(self):

        self.title = 'SCR Temperature Status'

        with ui.VBox():
            with ui.HBox():
                ui.Label(text='', flex=1)
                with ui.VBox():
                    ui.Label(text='Thermocouple 1 (&#8451;)', style='width: 195px;')
                    self.thermocouple_1_temperature = ui.LineEdit(text='', disabled=True)
                with ui.VBox():
                    ui.Label(text='Thermocouple 2 (&#8451;)', style='width: 195px;')
                    self.thermocouple_2_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='', flex=1)
                with ui.VBox():
                    ui.Label(text='Thermocouple 3 (&#8451;)', style='width: 195px;')
                    self.thermocouple_3_temperature = ui.LineEdit(text='', disabled=True)
                with ui.VBox():
                    ui.Label(text='Thermocouple 4 (&#8451;)', style='width: 195px;')
                    self.thermocouple_4_temperature = ui.LineEdit(text='', disabled=True)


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

            self.thermocouple_1_temperature.text = '%f' % event.keysight2_data[0].toFixed(2)
            self.thermocouple_2_temperature.text = '%f' % event.keysight2_data[1].toFixed(2)
            self.thermocouple_3_temperature.text = '%f' % event.keysight2_data[2].toFixed(2)
            self.thermocouple_4_temperature.text = '%f' % event.keysight2_data[3].toFixed(2)

            self._nevents += 1
