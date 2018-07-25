from flexx import ui, event

from ipc_relay import relay


class SMC1ControlWidget(ui.GroupWidget):

    def init(self):

        self.title = 'Heat Exchanger Chiller Control'

        with ui.VBox():
            with ui.HBox():
                with ui.VBox(flex=1):
                    self.run_button = ui.Button(text='Run', flex=1)
                    self.run_button.connect('mouse_down', self._run_button_clicked)
                with ui.VBox(flex=1):
                    self.stop_button = ui.Button(text='Stop', flex=1)
                    self.stop_button.connect('mouse_down', self._stop_button_clicked)
                with ui.VBox():
                    ui.Label(text='SV (&#8451;)')
                    self.sv = ui.LineEdit(text='')
                    self.sv.connect('submit', self._sv_submitted)
                with ui.VBox():
                    ui.Label(text='PV (&#8451;)')
                    self.pv = ui.LineEdit(text='', disabled=True)
        
    @relay.connect('smc1_status')  # note that we connect to relay
    def _push_smc1_status(self, *events):

        if not self.session.status:
            return relay.disconnect('smc1_status:' + self.id)
        self.emit('smc1_status', events[-1])

    def _run_button_clicked(self, *events):

        relay.commands.put(('smc1_run', ))

    def _stop_button_clicked(self, *events):

        relay.commands.put(('smc1_stop', ))

    def _sv_submitted(self, *events):

        try:
            value = float(self.sv.text)
            if value < -5 or 25 < value:
                self.sv.style = 'background-color: #ff0000;'
            else:
                self.sv.style = 'background-color: #ffffff;'
                relay.commands.put(('smc1_set_temperature', value))
        except ValueError:
            self.sv.style = 'background-color: #ff0000;'

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!smc1_status')
        def _update_smc1_status(self, *events):

            event = events[-1]

            self.pv.text = '%f' % (event.data[0] / 10.0).toFixed(1)
            if not self._nevents or self.sv.disabled:
                self.sv.text = '%f' % (event.data[11] / 10.0)

            self._nevents += 1
