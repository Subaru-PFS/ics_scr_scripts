from flexx import ui, event

from ipc_relay import relay

import os, sys
sys.path.append(os.path.abspath('./qt+ipc'))
from scr_sps_tcs_config import config


class SMC1Lytron1PowerControlWidget(ui.GroupWidget):

    def init(self):

        self.title = 'Heat Exchanger Chiller Power Control'

        with ui.VBox():
            with ui.HBox():
                ui.Label(text='Lytron', flex=1)
                self.lytron_power_on_button = ui.Button(text='On', style='width: 72px; height: 24px;')
                self.lytron_power_on_button.connect('mouse_down', self._lytron_power_on_button_clicked)
                self.lytron_power = ui.Label(text='', style='width: 120px; border: solid 1px;')
                self.lytron_power_off_button = ui.Button(text='Off', style='width: 72px; height: 24px;')
                self.lytron_power_off_button.connect('mouse_down', self._lytron_power_off_button_clicked)
            with ui.HBox():
                ui.Label(text='SMC', flex=1)
                self.smc_power_on_button = ui.Button(text='On', style='width: 72px; height: 24px;')
                self.smc_power_on_button.connect('mouse_down', self._smc_power_on_button_clicked)
                self.smc_power = ui.Label(text='', style='width: 120px; border: solid 1px;')
                self.smc_power_off_button = ui.Button(text='Off', style='width: 72px; height: 24px;')
                self.smc_power_off_button.connect('mouse_down', self._smc_power_off_button_clicked)
        
    @relay.connect('etn3_status')  # note that we connect to relay
    def _push_etn3_status(self, *events):

        if not self.session.status:
            return relay.disconnect('etn3_status:' + self.id)
        self.emit('etn3_status', events[-1])

    def _lytron_power_on_button_clicked(self, *events):

        relay.commands.put(('etn3_set_state', config.scr.lytron.power.channel, 1))

    def _lytron_power_off_button_clicked(self, *events):

        relay.commands.put(('etn3_set_state', config.scr.lytron.power.channel, 0))

    def _smc_power_on_button_clicked(self, *events):

        relay.commands.put(('etn3_set_state', config.scr.smc.power.channel, 1))

    def _smc_power_off_button_clicked(self, *events):

        relay.commands.put(('etn3_set_state', config.scr.smc.power.channel, 0))

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!etn3_status')
        def _update_etn3_status(self, *events):

            event = events[-1]

            _valve_state_text = ('Off', 'On')
            _valve_state_style_sheet = ('background-color: #ffff00;', 'background-color: #00ff00;')
            
            self.lytron_power.text = _valve_state_text[event.data[config.scr.lytron.power.channel - 1]]
            self.lytron_power.style = _valve_state_style_sheet[event.data[config.scr.lytron.power.channel - 1]]
            self.smc_power.text = _valve_state_text[event.data[config.scr.smc.power.channel - 1]]
            self.smc_power.style = _valve_state_style_sheet[event.data[config.scr.smc.power.channel - 1]]

            self._nevents += 1
