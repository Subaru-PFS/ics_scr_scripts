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
        
    @relay.connect('system_info')  # note that we connect to relay
    def _push_info(self, *events):

        if not self.session.status:
            return relay.disconnect('system_info:' + self.id)
        self.emit('system_info', events[-1])

    def _chiller_supply_valve_open_button_clicked(self, *events):

        relay.commands.put(('eaton2_state_change', 5, 1))
        relay.commands.put(('eaton2_state_change', 6, 1))

    def _chiller_supply_valve_close_button_clicked(self, *events):

        relay.commands.put(('eaton2_state_change', 5, 0))
        relay.commands.put(('eaton2_state_change', 6, 1))

    def _chiller_return_valve_open_button_clicked(self, *events):

        relay.commands.put(('eaton2_state_change', 7, 1))
        relay.commands.put(('eaton2_state_change', 8, 1))

    def _chiller_return_valve_close_button_clicked(self, *events):

        relay.commands.put(('eaton2_state_change', 7, 0))
        relay.commands.put(('eaton2_state_change', 8, 1))

    def _heat_exchanger_supply_valve_open_button_clicked(self, *events):

        relay.commands.put(('eaton2_state_change', 9, 1))
        relay.commands.put(('eaton2_state_change', 10, 1))

    def _heat_exchanger_supply_valve_close_button_clicked(self, *events):

        relay.commands.put(('eaton2_state_change', 9, 0))
        relay.commands.put(('eaton2_state_change', 10, 1))

    def _heat_exchanger_return_valve_open_button_clicked(self, *events):

        relay.commands.put(('eaton2_state_change', 11, 1))
        relay.commands.put(('eaton2_state_change', 12, 1))

    def _heat_exchanger_return_valve_close_button_clicked(self, *events):

        relay.commands.put(('eaton2_state_change', 11, 0))
        relay.commands.put(('eaton2_state_change', 12, 1))

    def _manifold_intake_valve_normal_button_clicked(self, *events):

        relay.commands.put(('eaton2_state_change', 13, 1))
        relay.commands.put(('eaton2_state_change', 14, 1))

    def _manifold_intake_valve_backup_button_clicked(self, *events):

        relay.commands.put(('eaton2_state_change', 13, 0))
        relay.commands.put(('eaton2_state_change', 14, 1))

    def _manifold_outlet_valve_normal_button_clicked(self, *events):

        relay.commands.put(('eaton2_state_change', 15, 1))
        relay.commands.put(('eaton2_state_change', 16, 1))

    def _manifold_outlet_valve_backup_button_clicked(self, *events):

        relay.commands.put(('eaton2_state_change', 15, 0))
        relay.commands.put(('eaton2_state_change', 16, 1))

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!system_info')
        def _update_info(self, *events):

            event = events[-1]

            self.chiller_supply_valve.text = 'OPEN' if event.eaton2_states[4] else 'CLOSED'
            self.chiller_supply_valve.style = 'background: #0f0;' if event.eaton2_states[4] else 'background: #f00;'
            self.chiller_return_valve.text = 'OPEN' if event.eaton2_states[6] else 'CLOSED'
            self.chiller_return_valve.style = 'background: #0f0;' if event.eaton2_states[6] else 'background: #f00;'
            self.heat_exchanger_supply_valve.text = 'OPEN' if event.eaton2_states[8] else 'CLOSED'
            self.heat_exchanger_supply_valve.style = 'background: #0f0;' if event.eaton2_states[8] else 'background: #f00;'
            self.heat_exchanger_return_valve.text = 'OPEN' if event.eaton2_states[10] else 'CLOSED'
            self.heat_exchanger_return_valve.style = 'background: #0f0;' if event.eaton2_states[10] else 'background: #f00;'
            self.manifold_intake_valve.text = 'CHILLER' if event.eaton2_states[12] else 'HEAT EXCHANGER'
            self.manifold_intake_valve.style = 'background: #0f0;' if event.eaton2_states[12] else 'background: #ff0;'
            self.manifold_outlet_valve.text = 'CHILLER' if event.eaton2_states[14] else 'HEAT EXCHANGER'
            self.manifold_outlet_valve.style = 'background: #0f0;' if event.eaton2_states[14] else 'background: #ff0;'

            self._nevents += 1
