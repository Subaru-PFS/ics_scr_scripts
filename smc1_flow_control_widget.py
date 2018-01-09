from flexx import ui, event

from ipc_relay import relay


class SMC1FlowControlWidget(ui.GroupWidget):

    def init(self):

        self.title = 'Heat Exchanger Coolant Flow Control'

        with ui.VBox():
            with ui.HBox():
                ui.Label(text='Chiller Supply', flex=1)
                self.chiller_supply_valve_open_button = ui.Button(text='Open', style='width: 72px; height: 24px;')
                self.chiller_supply_valve_open_button.connect('mouse_down', self._chiller_supply_valve_open_button_clicked)
                self.chiller_supply_valve = ui.LineEdit(text='')
                self.chiller_supply_valve_close_button = ui.Button(text='Close', style='width: 72px; height: 24px;')
                self.chiller_supply_valve_close_button.connect('mouse_down', self._chiller_supply_valve_close_button_clicked)
            with ui.HBox():
                ui.Label(text='Chiller Return', flex=1)
                self.chiller_return_valve_open_button = ui.Button(text='Open', style='width: 72px; height: 24px;')
                self.chiller_return_valve_open_button.connect('mouse_down', self._chiller_return_valve_open_button_clicked)
                self.chiller_return_valve = ui.LineEdit(text='')
                self.chiller_return_valve_close_button = ui.Button(text='Close', style='width: 72px; height: 24px;')
                self.chiller_return_valve_close_button.connect('mouse_down', self._chiller_return_valve_close_button_clicked)
        
    @relay.connect('eaton_info')  # note that we connect to relay
    def _push_info(self, *events):

        if not self.session.status:
            return relay.disconnect('eaton_info:' + self.id)
        self.emit('eaton_info', events[-1])

    def _chiller_supply_valve_open_button_clicked(self, *events):

        relay.commands.put(('eaton1_state_change', 1, 1))
        relay.commands.put(('eaton1_state_change', 9, 1))

    def _chiller_supply_valve_close_button_clicked(self, *events):

        relay.commands.put(('eaton1_state_change', 1, 0))
        relay.commands.put(('eaton1_state_change', 9, 1))

    def _chiller_return_valve_open_button_clicked(self, *events):

        relay.commands.put(('eaton1_state_change', 2, 1))
        relay.commands.put(('eaton1_state_change', 10, 1))

    def _chiller_return_valve_close_button_clicked(self, *events):

        relay.commands.put(('eaton1_state_change', 2, 0))
        relay.commands.put(('eaton1_state_change', 10, 1))

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!eaton_info')
        def _update_info(self, *events):

            event = events[-1]

            self.chiller_supply_valve.text = 'OPEN' if event.eaton1_states[0] else 'CLOSED'
            self.chiller_supply_valve.style = 'background: #0f0;' if event.eaton1_states[0] else 'background: #f00;'
            self.chiller_return_valve.text = 'OPEN' if event.eaton1_states[1] else 'CLOSED'
            self.chiller_return_valve.style = 'background: #0f0;' if event.eaton1_states[1] else 'background: #f00;'

            self._nevents += 1
