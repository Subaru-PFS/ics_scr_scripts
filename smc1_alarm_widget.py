from flexx import ui, event

from ipc_relay import relay


class SMC1AlarmWidget(ui.GroupWidget):

    hrz_alarm_flag_1_labels = [
        '[00] Water Leak Detect Fault',
        '[01] Incorrect Phase Error Fault',
        '[02] Refrigerant High Pressure Fault',
        '[03] Compressor Overheat Fault',
        '[04] Reservoir Low Level Fault',
        '[05] Reservoir Low Level Warning',
        '[06] Reservoir High Level Warning',
        '[07] Temperature Fuse Cutout Fault',
        '[08] Reservoir High Temperature Fault',
        None,
        '[10] Reservoir High Temp Warning',
        '[11] Return Low Flow Fault',
        '[12] Return Low Flow Warning',
        '[13] Heater Breaker Trip Fault',
        '[14] Pump Breaker Trip Fault',
        '[15] Compressor Breaker Trip Fault',
    ]
    hrz_alarm_flag_2_labels = [
        '[16] Interlock Fuse Cutout Fault',
        '[17] DC Power Fuse Cutout Warning',
        '[18] Fan Motor Stop Warning',
        '[19] Internal Pump Time Out Warning',
        '[20] Controller Error Fault',
        '[21] Memory Data Error Fault',
        '[22] Communication Error Warning',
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

        self.title = 'Heat Exchanger Chiller Alarm'

        with ui.VBox(spacing=-1):
            for i in range(len(SMC1AlarmWidget.hrz_alarm_flag_1_labels)):
                if SMC1AlarmWidget.hrz_alarm_flag_1_labels[i] is not None:
                    setattr(
                        self, 'alarm_flag_1_%d' % i,
                        ui.Label(text=SMC1AlarmWidget.hrz_alarm_flag_1_labels[i], style='border: solid 1px;')
                    )
            for i in range(len(SMC1AlarmWidget.hrz_alarm_flag_2_labels)):
                if SMC1AlarmWidget.hrz_alarm_flag_2_labels[i] is not None:
                    setattr(
                        self, 'alarm_flag_2_%d' % i,
                        ui.Label(text=SMC1AlarmWidget.hrz_alarm_flag_2_labels[i], style='border: solid 1px;')
                    )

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

            self.alarm_flag_1_0.style = 'background-color: #ff0000;' if event.smc1[5] & (1 << 0) else 'background-color: #ffffff;'
            self.alarm_flag_1_1.style = 'background-color: #ff0000;' if event.smc1[5] & (1 << 1) else 'background-color: #ffffff;'
            self.alarm_flag_1_2.style = 'background-color: #ff0000;' if event.smc1[5] & (1 << 2) else 'background-color: #ffffff;'
            self.alarm_flag_1_3.style = 'background-color: #ff0000;' if event.smc1[5] & (1 << 3) else 'background-color: #ffffff;'
            self.alarm_flag_1_4.style = 'background-color: #ff0000;' if event.smc1[5] & (1 << 4) else 'background-color: #ffffff;'
            self.alarm_flag_1_5.style = 'background-color: #ffff00;' if event.smc1[5] & (1 << 5) else 'background-color: #ffffff;'
            self.alarm_flag_1_6.style = 'background-color: #ffff00;' if event.smc1[5] & (1 << 6) else 'background-color: #ffffff;'
            self.alarm_flag_1_7.style = 'background-color: #ff0000;' if event.smc1[5] & (1 << 7) else 'background-color: #ffffff;'
            self.alarm_flag_1_8.style = 'background-color: #ff0000;' if event.smc1[5] & (1 << 8) else 'background-color: #ffffff;'
            self.alarm_flag_1_10.style = 'background-color: #ffff00;' if event.smc1[5] & (1 << 10) else 'background-color: #ffffff;'
            self.alarm_flag_1_11.style = 'background-color: #ff0000;' if event.smc1[5] & (1 << 11) else 'background-color: #ffffff;'
            self.alarm_flag_1_12.style = 'background-color: #ffff00;' if event.smc1[5] & (1 << 12) else 'background-color: #ffffff;'
            self.alarm_flag_1_13.style = 'background-color: #ff0000;' if event.smc1[5] & (1 << 13) else 'background-color: #ffffff;'
            self.alarm_flag_1_14.style = 'background-color: #ff0000;' if event.smc1[5] & (1 << 14) else 'background-color: #ffffff;'
            self.alarm_flag_1_15.style = 'background-color: #ff0000;' if event.smc1[5] & (1 << 15) else 'background-color: #ffffff;'

            self.alarm_flag_2_0.style = 'background-color: #ff0000;' if event.smc1[6] & (1 << 0) else 'background-color: #ffffff;'
            self.alarm_flag_2_1.style = 'background-color: #ffff00;' if event.smc1[6] & (1 << 1) else 'background-color: #ffffff;'
            self.alarm_flag_2_2.style = 'background-color: #ffff00;' if event.smc1[6] & (1 << 2) else 'background-color: #ffffff;'
            self.alarm_flag_2_3.style = 'background-color: #ffff00;' if event.smc1[6] & (1 << 3) else 'background-color: #ffffff;'
            self.alarm_flag_2_4.style = 'background-color: #ff0000;' if event.smc1[6] & (1 << 4) else 'background-color: #ffffff;'
            self.alarm_flag_2_5.style = 'background-color: #ff0000;' if event.smc1[6] & (1 << 5) else 'background-color: #ffffff;'
            self.alarm_flag_2_6.style = 'background-color: #ffff00;' if event.smc1[6] & (1 << 6) else 'background-color: #ffffff;'

            self._nevents += 1
