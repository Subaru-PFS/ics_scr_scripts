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
            with ui.HBox():
                ui.Label(text='Heat Exchanger Supply', flex=1)
                self.heat_exchanger_supply_valve_close_button = ui.Button(text='Close', style='width: 72px; height: 24px;')
                self.heat_exchanger_supply_valve_close_button.connect('mouse_down', self._heat_exchanger_supply_valve_close_button_clicked)
                self.heat_exchanger_supply_valve = ui.Label(text='', style='width: 195px; border: solid 1px; text-align: center;')
                self.heat_exchanger_supply_valve_open_button = ui.Button(text='Open', style='width: 72px; height: 24px;')
                self.heat_exchanger_supply_valve_open_button.connect('mouse_down', self._heat_exchanger_supply_valve_open_button_clicked)
            with ui.HBox():
                ui.Label(text='Heat Exchanger Return', flex=1)
                self.heat_exchanger_return_valve_close_button = ui.Button(text='Close', style='width: 72px; height: 24px;')
                self.heat_exchanger_return_valve_close_button.connect('mouse_down', self._heat_exchanger_return_valve_close_button_clicked)
                self.heat_exchanger_return_valve = ui.Label(text='', style='width: 195px; border: solid 1px; text-align: center;')
                self.heat_exchanger_return_valve_open_button = ui.Button(text='Open', style='width: 72px; height: 24px;')
                self.heat_exchanger_return_valve_open_button.connect('mouse_down', self._heat_exchanger_return_valve_open_button_clicked)
            with ui.HBox():
                ui.Label(text='Manifold Intake', flex=1)
                self.manifold_intake_valve_normal_button = ui.Button(text='Normal', style='width: 72px; height: 24px;')
                self.manifold_intake_valve_normal_button.connect('mouse_down', self._manifold_intake_valve_normal_button_clicked)
                self.manifold_intake_valve = ui.Label(text='', style='width: 195px; border: solid 1px; text-align: center;')
                self.manifold_intake_valve_backup_button = ui.Button(text='Backup', style='width: 72px; height: 24px;')
                self.manifold_intake_valve_backup_button.connect('mouse_down', self._manifold_intake_valve_backup_button_clicked)
            with ui.HBox():
                ui.Label(text='Manifold Output', flex=1)
                self.manifold_output_valve_normal_button = ui.Button(text='Normal', style='width: 72px; height: 24px;')
                self.manifold_output_valve_normal_button.connect('mouse_down', self._manifold_output_valve_normal_button_clicked)
                self.manifold_output_valve = ui.Label(text='', style='width: 195px; border: solid 1px; text-align: center;')
                self.manifold_output_valve_backup_button = ui.Button(text='Backup', style='width: 72px; height: 24px;')
                self.manifold_output_valve_backup_button.connect('mouse_down', self._manifold_output_valve_backup_button_clicked)
            with ui.HBox():
                ui.Label(text='Manifold Supply 1', flex=1)
                self.manifold_supply_1_valve_open_button = ui.Button(text='Open', style='width: 72px; height: 24px;')
                self.manifold_supply_1_valve_open_button.connect('mouse_down', self._manifold_supply_1_valve_open_button_clicked)
                self.manifold_supply_1_valve = ui.Label(text='', style='width: 195px; border: solid 1px; text-align: center;')
                self.manifold_supply_1_valve_close_button = ui.Button(text='Close', style='width: 72px; height: 24px;')
                self.manifold_supply_1_valve_close_button.connect('mouse_down', self._manifold_supply_1_valve_close_button_clicked)
            with ui.HBox():
                ui.Label(text='Manifold Supply 2', flex=1)
                self.manifold_supply_2_valve_open_button = ui.Button(text='Open', style='width: 72px; height: 24px;')
                self.manifold_supply_2_valve_open_button.connect('mouse_down', self._manifold_supply_2_valve_open_button_clicked)
                self.manifold_supply_2_valve = ui.Label(text='', style='width: 195px; border: solid 1px; text-align: center;')
                self.manifold_supply_2_valve_close_button = ui.Button(text='Close', style='width: 72px; height: 24px;')
                self.manifold_supply_2_valve_close_button.connect('mouse_down', self._manifold_supply_2_valve_close_button_clicked)
            with ui.HBox():
                ui.Label(text='Manifold Supply 3', flex=1)
                self.manifold_supply_3_valve_open_button = ui.Button(text='Open', style='width: 72px; height: 24px;')
                self.manifold_supply_3_valve_open_button.connect('mouse_down', self._manifold_supply_3_valve_open_button_clicked)
                self.manifold_supply_3_valve = ui.Label(text='', style='width: 195px; border: solid 1px; text-align: center;')
                self.manifold_supply_3_valve_close_button = ui.Button(text='Close', style='width: 72px; height: 24px;')
                self.manifold_supply_3_valve_close_button.connect('mouse_down', self._manifold_supply_3_valve_close_button_clicked)
            with ui.HBox():
                ui.Label(text='Manifold Supply 4', flex=1)
                self.manifold_supply_4_valve_open_button = ui.Button(text='Open', style='width: 72px; height: 24px;')
                self.manifold_supply_4_valve_open_button.connect('mouse_down', self._manifold_supply_4_valve_open_button_clicked)
                self.manifold_supply_4_valve = ui.Label(text='', style='width: 195px; border: solid 1px; text-align: center;')
                self.manifold_supply_4_valve_close_button = ui.Button(text='Close', style='width: 72px; height: 24px;')
                self.manifold_supply_4_valve_close_button.connect('mouse_down', self._manifold_supply_4_valve_close_button_clicked)
        
    @relay.connect('keys_info')  # note that we connect to relay
    def _push_info(self, *events):

        if not self.session.status:
            return relay.disconnect('keys_info:' + self.id)
        self.emit('keys_info', events[-1])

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

    def _manifold_output_valve_normal_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', 8, 1))
        relay.commands.put(('etn1_state_change', 16, 1))

    def _manifold_output_valve_backup_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', 8, 0))
        relay.commands.put(('etn1_state_change', 16, 1))

    def _manifold_supply_1_valve_open_button_clicked(self, *events):

        relay.commands.put(('etn2_state_change', 1, 1))
        relay.commands.put(('etn2_state_change', 9, 1))

    def _manifold_supply_1_valve_close_button_clicked(self, *events):

        relay.commands.put(('etn2_state_change', 1, 0))
        relay.commands.put(('etn2_state_change', 9, 1))

    def _manifold_supply_2_valve_open_button_clicked(self, *events):

        relay.commands.put(('etn2_state_change', 2, 1))
        relay.commands.put(('etn2_state_change', 10, 1))

    def _manifold_supply_2_valve_close_button_clicked(self, *events):

        relay.commands.put(('etn2_state_change', 2, 0))
        relay.commands.put(('etn2_state_change', 10, 1))

    def _manifold_supply_3_valve_open_button_clicked(self, *events):

        relay.commands.put(('etn2_state_change', 3, 1))
        relay.commands.put(('etn2_state_change', 11, 1))

    def _manifold_supply_3_valve_close_button_clicked(self, *events):

        relay.commands.put(('etn2_state_change', 3, 0))
        relay.commands.put(('etn2_state_change', 11, 1))

    def _manifold_supply_4_valve_open_button_clicked(self, *events):

        relay.commands.put(('etn2_state_change', 4, 1))
        relay.commands.put(('etn2_state_change', 12, 1))

    def _manifold_supply_4_valve_close_button_clicked(self, *events):

        relay.commands.put(('etn2_state_change', 4, 0))
        relay.commands.put(('etn2_state_change', 12, 1))

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!keys_info')
        def _update_info(self, *events):

            event = events[-1]

            threshold = 60.0
            valve_text = ('INTERMEDIATE', 'CLOSED', 'OPEN', 'ERROR')
            manifold_intake_output_valve_text = ('INTERMEDIATE', 'HEAT EXCHANGER', 'CHILLER', 'ERROR')
            valve_style = ('background: #fff;', 'background: #ff0;', 'background: #0f0;', 'background: #f00;')
            heat_exchanger_supply_return_valve_style = ('background: #fff;', 'background: #0f0;', 'background: #ff0;', 'background: #f00;')
            chiller_supply_valve = 2 * (event.keys1[46 - 1] > threshold) + (event.keys1[45 - 1] > threshold)
            chiller_return_valve = 2 * (event.keys1[48 - 1] > threshold) + (event.keys1[47 - 1] > threshold)
            heat_exchanger_supply_valve = 2 * (event.keys1[50 - 1] > threshold) + (event.keys1[49 - 1] > threshold)
            heat_exchanger_return_valve = 2 * (event.keys1[52 - 1] > threshold) + (event.keys1[51 - 1] > threshold)
            manifold_intake_valve = 2 * (event.keys1[54 - 1] > threshold) + (event.keys1[53 - 1] > threshold)
            manifold_output_valve = 2 * (event.keys1[56 - 1] > threshold) + (event.keys1[55 - 1] > threshold)
            manifold_supply_1_valve = 2 * (event.keys2[42 - 1] > threshold) + (event.keys2[41 - 1] > threshold)
            manifold_supply_2_valve = 2 * (event.keys2[44 - 1] > threshold) + (event.keys2[43 - 1] > threshold)
            manifold_supply_3_valve = 2 * (event.keys2[46 - 1] > threshold) + (event.keys2[45 - 1] > threshold)
            manifold_supply_4_valve = 2 * (event.keys2[48 - 1] > threshold) + (event.keys2[47 - 1] > threshold)

            self.chiller_supply_valve.text = valve_text[chiller_supply_valve]
            self.chiller_supply_valve.style = valve_style[chiller_supply_valve]
            self.chiller_return_valve.text = valve_text[chiller_return_valve]
            self.chiller_return_valve.style = valve_style[chiller_return_valve]
            self.heat_exchanger_supply_valve.text = valve_text[heat_exchanger_supply_valve]
            self.heat_exchanger_supply_valve.style = heat_exchanger_supply_return_valve_style[heat_exchanger_supply_valve]
            self.heat_exchanger_return_valve.text = valve_text[heat_exchanger_return_valve]
            self.heat_exchanger_return_valve.style = heat_exchanger_supply_return_valve_style[heat_exchanger_return_valve]
            self.manifold_intake_valve.text = manifold_intake_output_valve_text[manifold_intake_valve]
            self.manifold_intake_valve.style = valve_style[manifold_intake_valve]
            self.manifold_output_valve.text = manifold_intake_output_valve_text[manifold_output_valve]
            self.manifold_output_valve.style = valve_style[manifold_output_valve]
            self.manifold_supply_1_valve.text = valve_text[manifold_supply_1_valve]
            self.manifold_supply_1_valve.style = valve_style[manifold_supply_1_valve]
            self.manifold_supply_2_valve.text = valve_text[manifold_supply_2_valve]
            self.manifold_supply_2_valve.style = valve_style[manifold_supply_2_valve]
            self.manifold_supply_3_valve.text = valve_text[manifold_supply_3_valve]
            self.manifold_supply_3_valve.style = valve_style[manifold_supply_3_valve]
            self.manifold_supply_4_valve.text = valve_text[manifold_supply_4_valve]
            self.manifold_supply_4_valve.style = valve_style[manifold_supply_4_valve]

            self._nevents += 1
