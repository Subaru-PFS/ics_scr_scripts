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
                self.chiller_supply_valve = ui.Label(text='', style='width: 195px; border: solid 1px; text-align: center;')
                self.chiller_supply_valve_close_button = ui.Button(text='Close', style='width: 72px; height: 24px;')
                self.chiller_supply_valve_close_button.connect('mouse_down', self._chiller_supply_valve_close_button_clicked)
            with ui.HBox():
                ui.Label(text='Chiller Return', flex=1)
                self.chiller_return_valve_open_button = ui.Button(text='Open', style='width: 72px; height: 24px;')
                self.chiller_return_valve_open_button.connect('mouse_down', self._chiller_return_valve_open_button_clicked)
                self.chiller_return_valve = ui.Label(text='', style='width: 195px; border: solid 1px; text-align: center;')
                self.chiller_return_valve_close_button = ui.Button(text='Close', style='width: 72px; height: 24px;')
                self.chiller_return_valve_close_button.connect('mouse_down', self._chiller_return_valve_close_button_clicked)
        
    @relay.connect('keys1_info')  # note that we connect to relay
    def _push_info(self, *events):

        if not self.session.status:
            return relay.disconnect('keys1_info:' + self.id)
        self.emit('keys1_info', events[-1])

    def _chiller_supply_valve_open_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', 1, 1))
        relay.commands.put(('etn1_state_change', 9, 1))

    def _chiller_supply_valve_close_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', 1, 0))
        relay.commands.put(('etn1_state_change', 9, 1))

    def _chiller_return_valve_open_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', 2, 1))
        relay.commands.put(('etn1_state_change', 10, 1))

    def _chiller_return_valve_close_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', 2, 0))
        relay.commands.put(('etn1_state_change', 10, 1))

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!keys1_info')
        def _update_info(self, *events):

            event = events[-1]

            threshold = 60.0
            valve_text = ('INTERMEDIATE', 'CLOSED', 'OPEN', 'ERROR')
            valve_style = ('background: #fff;', 'background: #ff0;', 'background: #0f0;', 'background: #f00;')
            chiller_supply_valve = 2 * (event.keys1[42 - 1] > threshold) + (event.keys1[41 - 1] > threshold)
            chiller_return_valve = 2 * (event.keys1[44 - 1] > threshold) + (event.keys1[43 - 1] > threshold)
            
            self.chiller_supply_valve.text = valve_text[chiller_supply_valve]
            self.chiller_supply_valve.style = valve_style[chiller_supply_valve]
            self.chiller_return_valve.text = valve_text[chiller_return_valve]
            self.chiller_return_valve.style = valve_style[chiller_return_valve]

            self._nevents += 1
