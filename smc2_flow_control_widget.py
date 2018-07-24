from flexx import ui, event

from ipc_relay import relay

import os, sys
sys.path.append(os.path.abspath('./qt+ipc'))
from scr_sps_tcs_config import config


class SMC2FlowControlWidget(ui.GroupWidget):

    def init(self):

        self.title = 'Spectrograph Coolant Flow Control'

        with ui.VBox():
            with ui.HBox():
                ui.Label(text='Chiller Supply', flex=1)
                self.chiller_supply_valve_open_button = ui.Button(text='Open', style='width: 72px; height: 24px;')
                self.chiller_supply_valve_open_button.connect('mouse_down', self._chiller_supply_valve_open_button_clicked)
                self.chiller_supply_valve = ui.Label(text='', style='width: 120px; border: solid 1px;')
                self.chiller_supply_valve_close_button = ui.Button(text='Close', style='width: 72px; height: 24px;')
                self.chiller_supply_valve_close_button.connect('mouse_down', self._chiller_supply_valve_close_button_clicked)
            with ui.HBox():
                ui.Label(text='Chiller Return', flex=1)
                self.chiller_return_valve_open_button = ui.Button(text='Open', style='width: 72px; height: 24px;')
                self.chiller_return_valve_open_button.connect('mouse_down', self._chiller_return_valve_open_button_clicked)
                self.chiller_return_valve = ui.Label(text='', style='width: 120px; border: solid 1px;')
                self.chiller_return_valve_close_button = ui.Button(text='Close', style='width: 72px; height: 24px;')
                self.chiller_return_valve_close_button.connect('mouse_down', self._chiller_return_valve_close_button_clicked)
            with ui.HBox():
                ui.Label(text='Manifold Intake', flex=1)
                self.manifold_intake_valve_normal_button = ui.Button(text='Normal', style='width: 72px; height: 24px;')
                self.manifold_intake_valve_normal_button.connect('mouse_down', self._manifold_intake_valve_normal_button_clicked)
                self.manifold_intake_valve = ui.Label(text='', style='width: 120px; border: solid 1px;')
                self.manifold_intake_valve_backup_button = ui.Button(text='Backup', style='width: 72px; height: 24px;')
                self.manifold_intake_valve_backup_button.connect('mouse_down', self._manifold_intake_valve_backup_button_clicked)
            with ui.HBox():
                ui.Label(text='Manifold Output', flex=1)
                self.manifold_output_valve_normal_button = ui.Button(text='Normal', style='width: 72px; height: 24px;')
                self.manifold_output_valve_normal_button.connect('mouse_down', self._manifold_output_valve_normal_button_clicked)
                self.manifold_output_valve = ui.Label(text='', style='width: 120px; border: solid 1px;')
                self.manifold_output_valve_backup_button = ui.Button(text='Backup', style='width: 72px; height: 24px;')
                self.manifold_output_valve_backup_button.connect('mouse_down', self._manifold_output_valve_backup_button_clicked)
            with ui.HBox():
                ui.Label(text='Manifold Supply 1', flex=1)
                self.manifold_supply_1_valve_open_button = ui.Button(text='Open', style='width: 72px; height: 24px;')
                self.manifold_supply_1_valve_open_button.connect('mouse_down', self._manifold_supply_1_valve_open_button_clicked)
                self.manifold_supply_1_valve = ui.Label(text='', style='width: 120px; border: solid 1px;')
                self.manifold_supply_1_valve_close_button = ui.Button(text='Close', style='width: 72px; height: 24px;')
                self.manifold_supply_1_valve_close_button.connect('mouse_down', self._manifold_supply_1_valve_close_button_clicked)
            with ui.HBox():
                ui.Label(text='Manifold Supply 2', flex=1)
                self.manifold_supply_2_valve_open_button = ui.Button(text='Open', style='width: 72px; height: 24px;')
                self.manifold_supply_2_valve_open_button.connect('mouse_down', self._manifold_supply_2_valve_open_button_clicked)
                self.manifold_supply_2_valve = ui.Label(text='', style='width: 120px; border: solid 1px;')
                self.manifold_supply_2_valve_close_button = ui.Button(text='Close', style='width: 72px; height: 24px;')
                self.manifold_supply_2_valve_close_button.connect('mouse_down', self._manifold_supply_2_valve_close_button_clicked)
            with ui.HBox():
                ui.Label(text='Manifold Supply 3', flex=1)
                self.manifold_supply_3_valve_open_button = ui.Button(text='Open', style='width: 72px; height: 24px;')
                self.manifold_supply_3_valve_open_button.connect('mouse_down', self._manifold_supply_3_valve_open_button_clicked)
                self.manifold_supply_3_valve = ui.Label(text='', style='width: 120px; border: solid 1px;')
                self.manifold_supply_3_valve_close_button = ui.Button(text='Close', style='width: 72px; height: 24px;')
                self.manifold_supply_3_valve_close_button.connect('mouse_down', self._manifold_supply_3_valve_close_button_clicked)
            with ui.HBox():
                ui.Label(text='Manifold Supply 4', flex=1)
                self.manifold_supply_4_valve_open_button = ui.Button(text='Open', style='width: 72px; height: 24px;')
                self.manifold_supply_4_valve_open_button.connect('mouse_down', self._manifold_supply_4_valve_open_button_clicked)
                self.manifold_supply_4_valve = ui.Label(text='', style='width: 120px; border: solid 1px;')
                self.manifold_supply_4_valve_close_button = ui.Button(text='Close', style='width: 72px; height: 24px;')
                self.manifold_supply_4_valve_close_button.connect('mouse_down', self._manifold_supply_4_valve_close_button_clicked)
        
    @relay.connect('keys1_status')  # note that we connect to relay
    def _push_keys1_status(self, *events):

        if not self.session.status:
            return relay.disconnect('keys1_status:' + self.id)
        self.emit('keys1_status', events[-1])

    @relay.connect('keys2_status')  # note that we connect to relay
    def _push_keys2_status(self, *events):

        if not self.session.status:
            return relay.disconnect('keys2_status:' + self.id)
        self.emit('keys2_status', events[-1])

    @relay.connect('etn3_status')  # note that we connect to relay
    def _push_etn3_status(self, *events):

        if not self.session.status:
            return relay.disconnect('etn3_status:' + self.id)
        self.emit('etn3_status', events[-1])

    def _chiller_supply_valve_open_button_clicked(self, *events):

        relay.commands.put(('etn3_state_change', config.sps.smc.supply_valve_power.channel, 1))

    def _chiller_supply_valve_close_button_clicked(self, *events):

        relay.commands.put(('etn3_state_change', config.sps.smc.supply_valve_power.channel, 0))

    def _chiller_return_valve_open_button_clicked(self, *events):

        relay.commands.put(('etn3_state_change', config.sps.smc.return_valve_power.channel, 1))

    def _chiller_return_valve_close_button_clicked(self, *events):

        relay.commands.put(('etn3_state_change', config.sps.smc.return_valve_power.channel, 0))

    def _manifold_intake_valve_normal_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', config.sps.manifold.intake_valve_direction.channel, 1))
        relay.commands.put(('etn1_state_change', config.sps.manifold.intake_valve_power.channel, 1))

    def _manifold_intake_valve_backup_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', config.sps.manifold.intake_valve_direction.channel, 0))
        relay.commands.put(('etn1_state_change', config.sps.manifold.intake_valve_power.channel, 1))

    def _manifold_output_valve_normal_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', config.sps.manifold.output_valve_direction.channel, 1))
        relay.commands.put(('etn1_state_change', config.sps.manifold.output_valve_power.channel, 1))

    def _manifold_output_valve_backup_button_clicked(self, *events):

        relay.commands.put(('etn1_state_change', config.sps.manifold.output_valve_direction.channel, 0))
        relay.commands.put(('etn1_state_change', config.sps.manifold.output_valve_power.channel, 1))

    def _manifold_supply_1_valve_open_button_clicked(self, *events):

        relay.commands.put(('etn2_state_change', config.sps.manifold.supply_1_valve_direction.channel, 1))
        relay.commands.put(('etn2_state_change', config.sps.manifold.supply_1_valve_power.channel, 1))

    def _manifold_supply_1_valve_close_button_clicked(self, *events):

        relay.commands.put(('etn2_state_change', config.sps.manifold.supply_1_valve_direction.channel, 0))
        relay.commands.put(('etn2_state_change', config.sps.manifold.supply_1_valve_power.channel, 1))

    def _manifold_supply_2_valve_open_button_clicked(self, *events):

        relay.commands.put(('etn2_state_change', config.sps.manifold.supply_2_valve_direction.channel, 1))
        relay.commands.put(('etn2_state_change', config.sps.manifold.supply_2_valve_power.channel, 1))

    def _manifold_supply_2_valve_close_button_clicked(self, *events):

        relay.commands.put(('etn2_state_change', config.sps.manifold.supply_2_valve_direction.channel, 0))
        relay.commands.put(('etn2_state_change', config.sps.manifold.supply_2_valve_power.channel, 1))

    def _manifold_supply_3_valve_open_button_clicked(self, *events):

        relay.commands.put(('etn2_state_change', config.sps.manifold.supply_3_valve_direction.channel, 1))
        relay.commands.put(('etn2_state_change', config.sps.manifold.supply_3_valve_power.channel, 1))

    def _manifold_supply_3_valve_close_button_clicked(self, *events):

        relay.commands.put(('etn2_state_change', config.sps.manifold.supply_3_valve_direction.channel, 0))
        relay.commands.put(('etn2_state_change', config.sps.manifold.supply_3_valve_power.channel, 1))

    def _manifold_supply_4_valve_open_button_clicked(self, *events):

        relay.commands.put(('etn2_state_change', config.sps.manifold.supply_4_valve_direction.channel, 1))
        relay.commands.put(('etn2_state_change', config.sps.manifold.supply_4_valve_power.channel, 1))

    def _manifold_supply_4_valve_close_button_clicked(self, *events):

        relay.commands.put(('etn2_state_change', config.sps.manifold.supply_4_valve_direction.channel, 0))
        relay.commands.put(('etn2_state_change', config.sps.manifold.supply_4_valve_power.channel, 1))

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!keys1_status')
        def _update_keys1_status(self, *events):

            event = events[-1]

            intake_valve_state = self._valve_state(event.keys1[config.sps.manifold.intake_valve_cw_limit.channel - 1], event.keys1[config.sps.manifold.intake_valve_ccw_limit.channel - 1])
            output_valve_state = self._valve_state(event.keys1[config.sps.manifold.output_valve_cw_limit.channel - 1], event.keys1[config.sps.manifold.output_valve_ccw_limit.channel - 1])
            self.manifold_intake_valve.text = self._3_way_valve_state_text[intake_valve_state]
            self.manifold_intake_valve.style = self._valve_state_style_sheet[intake_valve_state]
            self.manifold_output_valve.text = self._3_way_valve_state_text[output_valve_state]
            self.manifold_output_valve.style = self._valve_state_style_sheet[output_valve_state]

            self._nevents += 1

        @event.connect('!keys2_status')
        def _update_keys2_status(self, *events):

            event = events[-1]

            supply_1_valve_state = self._valve_state(event.keys2[config.sps.manifold.supply_1_valve_cw_limit.channel - 1], event.keys2[config.sps.manifold.supply_1_valve_ccw_limit.channel - 1])
            supply_2_valve_state = self._valve_state(event.keys2[config.sps.manifold.supply_2_valve_cw_limit.channel - 1], event.keys2[config.sps.manifold.supply_2_valve_ccw_limit.channel - 1])
            supply_3_valve_state = self._valve_state(event.keys2[config.sps.manifold.supply_3_valve_cw_limit.channel - 1], event.keys2[config.sps.manifold.supply_3_valve_ccw_limit.channel - 1])
            supply_4_valve_state = self._valve_state(event.keys2[config.sps.manifold.supply_4_valve_cw_limit.channel - 1], event.keys2[config.sps.manifold.supply_4_valve_ccw_limit.channel - 1])
            self.manifold_supply_1_valve.text = self._valve_state_text[supply_1_valve_state]
            self.manifold_supply_1_valve.style = self._valve_state_style_sheet[supply_1_valve_state]
            self.manifold_supply_2_valve.text = self._valve_state_text[supply_2_valve_state]
            self.manifold_supply_2_valve.style = self._valve_state_style_sheet[supply_2_valve_state]
            self.manifold_supply_3_valve.text = self._valve_state_text[supply_3_valve_state]
            self.manifold_supply_3_valve.style = self._valve_state_style_sheet[supply_3_valve_state]
            self.manifold_supply_4_valve.text = self._valve_state_text[supply_4_valve_state]
            self.manifold_supply_4_valve.style = self._valve_state_style_sheet[supply_4_valve_state]

            self._nevents += 1

        @event.connect('!etn3_status')
        def _update_etn3_status(self, *events):

            event = events[-1]

            _valve_state_text = ('Closed', 'Open')
            _valve_state_style_sheet = ('background-color: #ffff00;', 'background-color: #00ff00;')
            
            self.chiller_supply_valve.text = _valve_state_text[event.data[config.sps.smc.supply_valve_power.channel - 1]]
            self.chiller_supply_valve.style = _valve_state_style_sheet[event.data[config.sps.smc.supply_valve_power.channel - 1]]
            self.chiller_return_valve.text = _valve_state_text[event.data[config.sps.smc.return_valve_power.channel - 1]]
            self.chiller_return_valve.style = _valve_state_style_sheet[event.data[config.sps.smc.return_valve_power.channel - 1]]

            self._nevents += 1

        def _valve_state(v_cw, v_ccw, v_thld=60.0):

            return int(v_cw > v_thld) + 2 * int(v_ccw > v_thld)
            
        _valve_state_text = ('Intermediate', 'Closed', 'Open', 'Error')
        _3_way_valve_state_text = ('Intermediate', 'Heat Exchanger', 'Chiller', 'Error')
        _valve_state_style_sheet = ('background-color: #ffffff;', 'background-color: #ffff00;', 'background-color: #00ff00;', 'background-color: #ff0000;')
        _nc_valve_state_style_sheet = ('background-color: #ffffff;', 'background-color: #00ff00;', 'background-color: #ffff00;', 'background-color: #ff0000;')
