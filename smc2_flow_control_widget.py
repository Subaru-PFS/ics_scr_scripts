from flexx import ui, event

from ipc_relay import relay


class SMC2FlowControlWidget(ui.GroupWidget):

    def init(self):

        self.title = 'Spectrograph Coolant Flow Control'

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
            with ui.HBox():
                ui.Label(text='Heat Exchanger Supply', flex=1)
                self.heat_exchanger_supply_valve_open_button = ui.Button(text='Open', style='width: 72px; height: 24px;')
                self.heat_exchanger_supply_valve_open_button.connect('mouse_down', self._heat_exchanger_supply_valve_open_button_clicked)
                self.heat_exchanger_supply_valve = ui.LineEdit(text='')
                self.heat_exchanger_supply_valve_close_button = ui.Button(text='Close', style='width: 72px; height: 24px;')
                self.heat_exchanger_supply_valve_close_button.connect('mouse_down', self._heat_exchanger_supply_valve_close_button_clicked)
            with ui.HBox():
                ui.Label(text='Heat Exchanger Return', flex=1)
                self.heat_exchanger_return_valve_open_button = ui.Button(text='Open', style='width: 72px; height: 24px;')
                self.heat_exchanger_return_valve_open_button.connect('mouse_down', self._heat_exchanger_return_valve_open_button_clicked)
                self.heat_exchanger_return_valve = ui.LineEdit(text='')
                self.heat_exchanger_return_valve_close_button = ui.Button(text='Close', style='width: 72px; height: 24px;')
                self.heat_exchanger_return_valve_close_button.connect('mouse_down', self._heat_exchanger_return_valve_close_button_clicked)
            with ui.HBox():
                ui.Label(text='Manifold Intake', flex=1)
                self.manifold_intake_valve_normal_button = ui.Button(text='Normal', style='width: 72px; height: 24px;')
                self.manifold_intake_valve_normal_button.connect('mouse_down', self._manifold_intake_valve_normal_button_clicked)
                self.manifold_intake_valve = ui.LineEdit(text='')
                self.manifold_intake_valve_backup_button = ui.Button(text='Backup', style='width: 72px; height: 24px;')
                self.manifold_intake_valve_backup_button.connect('mouse_down', self._manifold_intake_valve_backup_button_clicked)
            with ui.HBox():
                ui.Label(text='Manifold Outlet', flex=1)
                self.manifold_outlet_valve_normal_button = ui.Button(text='Normal', style='width: 72px; height: 24px;')
                self.manifold_outlet_valve_normal_button.connect('mouse_down', self._manifold_outlet_valve_normal_button_clicked)
                self.manifold_outlet_valve = ui.LineEdit(text='')
                self.manifold_outlet_valve_backup_button = ui.Button(text='Backup', style='width: 72px; height: 24px;')
                self.manifold_outlet_valve_backup_button.connect('mouse_down', self._manifold_outlet_valve_backup_button_clicked)
        
    @relay.connect('keys1_info')  # note that we connect to relay
    def _push_info(self, *events):

        if not self.session.status:
            return relay.disconnect('keys1_info:' + self.id)
        self.emit('keys1_info', events[-1])

    def _chiller_supply_valve_open_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', 3, 1))
        relay.commands.put(('etn1_state_change', 11, 1))

    def _chiller_supply_valve_close_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', 3, 0))
        relay.commands.put(('etn1_state_change', 11, 1))

    def _chiller_return_valve_open_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', 4, 1))
        relay.commands.put(('etn1_state_change', 12, 1))

    def _chiller_return_valve_close_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', 4, 0))
        relay.commands.put(('etn1_state_change', 12, 1))

    def _heat_exchanger_supply_valve_open_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', 5, 1))
        relay.commands.put(('etn1_state_change', 13, 1))

    def _heat_exchanger_supply_valve_close_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', 5, 0))
        relay.commands.put(('etn1_state_change', 13, 1))

    def _heat_exchanger_return_valve_open_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', 6, 1))
        relay.commands.put(('etn1_state_change', 14, 1))

    def _heat_exchanger_return_valve_close_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', 6, 0))
        relay.commands.put(('etn1_state_change', 14, 1))

    def _manifold_intake_valve_normal_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', 7, 1))
        relay.commands.put(('etn1_state_change', 15, 1))

    def _manifold_intake_valve_backup_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', 7, 0))
        relay.commands.put(('etn1_state_change', 15, 1))

    def _manifold_outlet_valve_normal_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', 8, 1))
        relay.commands.put(('etn1_state_change', 16, 1))

    def _manifold_outlet_valve_backup_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', 8, 0))
        relay.commands.put(('etn1_state_change', 16, 1))

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!keys1_info')
        def _update_info(self, *events):

            event = events[-1]

            threshold = 60.0
            valve_text = ('', 'CLOSED', 'OPEN', 'ERROR')
            valve3_text = ('', 'HEAT EXCHANGER', 'CHILLER', 'ERROR')
            valve_style = ('background: #fff;', 'background: #ff0;', 'background: #0f0;', 'background: #f00;')
            chiller_supply_valve = 2 * (event.readings[46 - 1] > threshold) + (event.readings[45 - 1] > threshold)
            chiller_return_valve = 2 * (event.readings[48 - 1] > threshold) + (event.readings[47 - 1] > threshold)
            heat_exchanger_supply_valve = 2 * (event.readings[50 - 1] > threshold) + (event.readings[49 - 1] > threshold)
            heat_exchanger_return_valve = 2 * (event.readings[52 - 1] > threshold) + (event.readings[51 - 1] > threshold)
            manifold_intake_valve = 2 * (event.readings[54 - 1] > threshold) + (event.readings[53 - 1] > threshold)
            manifold_outlet_valve = 2 * (event.readings[56 - 1] > threshold) + (event.readings[55 - 1] > threshold)

            self.chiller_supply_valve.text = valve_text[chiller_supply_valve]
            self.chiller_supply_valve.style = valve_style[chiller_supply_valve]
            self.chiller_return_valve.text = valve_text[chiller_return_valve]
            self.chiller_return_valve.style = valve_style[chiller_return_valve]
            self.heat_exchanger_supply_valve.text = valve_text[heat_exchanger_supply_valve]
            self.heat_exchanger_supply_valve.style = valve_style[heat_exchanger_supply_valve]
            self.heat_exchanger_return_valve.text = valve_text[heat_exchanger_return_valve]
            self.heat_exchanger_return_valve.style = valve_style[heat_exchanger_return_valve]
            self.manifold_intake_valve.text = valve3_text[manifold_intake_valve]
            self.manifold_intake_valve.style = valve_style[manifold_intake_valve]
            self.manifold_outlet_valve.text = valve3_text[manifold_outlet_valve]
            self.manifold_outlet_valve.style = valve_style[manifold_outlet_valve]

            self._nevents += 1
