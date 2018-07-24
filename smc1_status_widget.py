from flexx import ui, event

from ipc_relay import relay


class SMC1StatusWidget(ui.GroupWidget):

    hrz_status_flag_1_labels = [
        '[00] Run',
        '[01] Fault',
        '[02] Warning',
        None,
        None,
        '[05] Remote',
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
    ]
        
    def init(self):

        self.title = 'Heat Exchanger Chiller Status'

        with ui.VBox():
            with ui.VBox(spacing=-1):
                for i in range(len(SMC1StatusWidget.hrz_status_flag_1_labels)):
                    if SMC1StatusWidget.hrz_status_flag_1_labels[i] is not None:
                        setattr(
                            self, 'status_flag_1_%d' % i,
                            ui.Label(text=SMC1StatusWidget.hrz_status_flag_1_labels[i], style='border: solid 1px;')
                        )
            ui.Label(text='Discharging Temperature (&#8451;)')
            self.fluid_discharging_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Discharging Flow Rate', flex=0)
                self.fluid_discharging_flow_rate_unit = ui.Label(text='', flex=1)
            self.fluid_discharging_flow_rate = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Discharging Pressure', flex=0)
                self.fluid_discharging_pressure_unit = ui.Label(text='', flex=1)
            self.fluid_discharging_pressure = ui.LineEdit(text='', disabled=True)
            ui.Label(text='Set Temperature (&#8451;)')
            self.fluid_set_temperature = ui.LineEdit(text='', disabled=True)

    @relay.connect('smc1_status')  # note that we connect to relay
    def _push_smc1_status(self, *events):

        if not self.session.status:
            return relay.disconnect('smc1_status:' + self.id)
        self.emit('smc1_status', events[-1])

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!smc1_status')
        def _update_smc1_status(self, *events):

            event = events[-1]

            self.fluid_discharging_temperature.text = '%f' % (event.data[0] / 10.0).toFixed(1)
            if event.data[4] & (1 << 3):
                self.fluid_discharging_flow_rate_unit.text = '(GPM)'
            else:
                self.fluid_discharging_flow_rate_unit.text = '(&#8467;/m)'
            self.fluid_discharging_flow_rate.text = '%f' % (event.data[1] / 10.0)
            if event.data[4] & (1 << 4):
                self.fluid_discharging_pressure_unit.text = '(PSI)'
                self.fluid_discharging_pressure.text = '%d' % event.data[2]
            else:
                self.fluid_discharging_pressure_unit.text = '(MPa)'
                self.fluid_discharging_pressure.text = '%f' % (event.data[2] / 10.0)
            self.fluid_set_temperature.text = '%f' % (event.data[11] / 10.0).toFixed(1)

            self.status_flag_1_0.style = 'background-color: #00ff00;' if event.data[4] & (1 << 0) else 'background-color: #ffffff;'
            self.status_flag_1_1.style = 'background-color: #ff0000;' if event.data[4] & (1 << 1) else 'background-color: #ffffff;'
            self.status_flag_1_2.style = 'background-color: #ffff00;' if event.data[4] & (1 << 2) else 'background-color: #ffffff;'
            self.status_flag_1_5.style = 'background-color: #00ff00;' if event.data[4] & (1 << 5) else 'background-color: #ffffff;'

            self._nevents += 1
