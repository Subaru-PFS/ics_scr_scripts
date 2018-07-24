from flexx import ui, event

from ipc_relay import relay

import os, sys
sys.path.append(os.path.abspath('./qt+ipc'))
from scr_sps_tcs_config import config


class SMC1FlowControlWidget(ui.GroupWidget):

    def init(self):

        self.title = 'Heat Exchanger Coolant Flow Control'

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
        
    @relay.connect('etn3_status')  # note that we connect to relay
    def _push_etn3_status(self, *events):

        if not self.session.status:
            return relay.disconnect('etn3_status:' + self.id)
        self.emit('etn3_status', events[-1])

    def _chiller_supply_valve_open_button_clicked(self, *events):

        relay.commands.put(('etn3_state_change', config.scr.smc.supply_valve_power.channel, 1))

    def _chiller_supply_valve_close_button_clicked(self, *events):

        relay.commands.put(('etn3_state_change', config.scr.smc.supply_valve_power.channel, 0))

    def _chiller_return_valve_open_button_clicked(self, *events):

        relay.commands.put(('etn3_state_change', config.scr.smc.return_valve_power.channel, 1))

    def _chiller_return_valve_close_button_clicked(self, *events):

        relay.commands.put(('etn3_state_change', config.scr.smc.return_valve_power.channel, 0))

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!etn3_status')
        def _update_etn3_status(self, *events):

            event = events[-1]

            _valve_state_text = ('Closed', 'Open')
            _valve_state_style_sheet = ('background-color: #ffff00;', 'background-color: #00ff00;')
            
            self.chiller_supply_valve.text = _valve_state_text[event.data[config.scr.smc.supply_valve_power.channel - 1]]
            self.chiller_supply_valve.style = _valve_state_style_sheet[event.data[config.scr.smc.supply_valve_power.channel - 1]]
            self.chiller_return_valve.text = _valve_state_text[event.data[config.scr.smc.return_valve_power.channel - 1]]
            self.chiller_return_valve.style = _valve_state_style_sheet[event.data[config.scr.smc.return_valve_power.channel - 1]]

            self._nevents += 1
