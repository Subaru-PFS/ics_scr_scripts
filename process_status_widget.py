from flexx import ui, event

from ipc_relay import relay


class ProcessStatusWidget(ui.GroupWidget):

    def init(self):

        self.title = 'SCR Temperature Status'

        with ui.VBox():
            with ui.HBox():
                ui.Label(text='', flex=1)
                with ui.VBox():
                    ui.Label(text='Thermometer 1 (&#8451;)', style='width: 195px;')
                    self.thermometer_1_temperature = ui.LineEdit(text='', disabled=True)
                with ui.VBox():
                    ui.Label(text='Thermometer 2 (&#8451;)', style='width: 195px;')
                    self.thermometer_2_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='', flex=1)
                with ui.VBox():
                    ui.Label(text='Thermometer 3 (&#8451;)', style='width: 195px;')
                    self.thermometer_3_temperature = ui.LineEdit(text='', disabled=True)
                with ui.VBox():
                    ui.Label(text='Thermometer 4 (&#8451;)', style='width: 195px;')
                    self.thermometer_4_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='', flex=1)
                with ui.VBox():
                    ui.Label(text='Thermometer 5 (&#8451;)', style='width: 195px;')
                    self.thermometer_5_temperature = ui.LineEdit(text='', disabled=True)
                with ui.VBox():
                    ui.Label(text='Thermometer 6 (&#8451;)', style='width: 195px;')
                    self.thermometer_6_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='', flex=1)
                with ui.VBox():
                    ui.Label(text='Thermometer 7 (&#8451;)', style='width: 195px;')
                    self.thermometer_7_temperature = ui.LineEdit(text='', disabled=True)
                with ui.VBox():
                    ui.Label(text='Thermometer 8 (&#8451;)', style='width: 195px;')
                    self.thermometer_8_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='', flex=1)
                with ui.VBox():
                    ui.Label(text='Thermometer 9 (&#8451;)', style='width: 195px;')
                    self.thermometer_9_temperature = ui.LineEdit(text='', disabled=True)
                with ui.VBox():
                    ui.Label(text='Thermometer 10 (&#8451;)', style='width: 195px;')
                    self.thermometer_10_temperature = ui.LineEdit(text='', disabled=True)


    @relay.connect('keys3_info')  # note that we connect to relay
    def _push_info(self, *events):

        if not self.session.status:
            return relay.disconnect('keys3_info:' + self.id)
        self.emit('keys3_info', events[-1])

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!keys3_info')
        def _update_info(self, *events):

            event = events[-1]

            self.thermometer_1_temperature.text = '%f' % event.keys3[0].toFixed(2)
            self.thermometer_2_temperature.text = '%f' % event.keys3[1].toFixed(2)
            self.thermometer_3_temperature.text = '%f' % event.keys3[2].toFixed(2)
            self.thermometer_4_temperature.text = '%f' % event.keys3[3].toFixed(2)
            self.thermometer_5_temperature.text = '%f' % event.keys3[4].toFixed(2)
            self.thermometer_6_temperature.text = '%f' % event.keys3[5].toFixed(2)
            self.thermometer_7_temperature.text = '%f' % event.keys3[6].toFixed(2)
            self.thermometer_8_temperature.text = '%f' % event.keys3[7].toFixed(2)
            self.thermometer_9_temperature.text = '%f' % event.keys3[8].toFixed(2)
            self.thermometer_10_temperature.text = '%f' % event.keys3[9].toFixed(2)

            self._nevents += 1
