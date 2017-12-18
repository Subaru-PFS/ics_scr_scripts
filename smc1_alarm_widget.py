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

    @relay.connect('smc1_info')  # note that we connect to relay
    def _push_info(self, *events):

        if not self.session.status:
            return relay.disconnect('smc1_info:' + self.id)
        self.emit('smc1_info', events[-1])

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!smc1_info')
        def _update_info(self, *events):

            event = events[-1]

            self.alarm_flag_1_0.style = 'background: #f00;' if event.registers[5] & (1 << 0) else 'background: #fff;'
            self.alarm_flag_1_1.style = 'background: #f00;' if event.registers[5] & (1 << 1) else 'background: #fff;'
            self.alarm_flag_1_2.style = 'background: #f00;' if event.registers[5] & (1 << 2) else 'background: #fff;'
            self.alarm_flag_1_3.style = 'background: #f00;' if event.registers[5] & (1 << 3) else 'background: #fff;'
            self.alarm_flag_1_4.style = 'background: #f00;' if event.registers[5] & (1 << 4) else 'background: #fff;'
            self.alarm_flag_1_5.style = 'background: #ff0;' if event.registers[5] & (1 << 5) else 'background: #fff;'
            self.alarm_flag_1_6.style = 'background: #ff0;' if event.registers[5] & (1 << 6) else 'background: #fff;'
            self.alarm_flag_1_7.style = 'background: #f00;' if event.registers[5] & (1 << 7) else 'background: #fff;'
            self.alarm_flag_1_8.style = 'background: #f00;' if event.registers[5] & (1 << 8) else 'background: #fff;'
            self.alarm_flag_1_10.style = 'background: #ff0;' if event.registers[5] & (1 << 10) else 'background: #fff;'
            self.alarm_flag_1_11.style = 'background: #f00;' if event.registers[5] & (1 << 11) else 'background: #fff;'
            self.alarm_flag_1_12.style = 'background: #ff0;' if event.registers[5] & (1 << 12) else 'background: #fff;'
            self.alarm_flag_1_13.style = 'background: #f00;' if event.registers[5] & (1 << 13) else 'background: #fff;'
            self.alarm_flag_1_14.style = 'background: #f00;' if event.registers[5] & (1 << 14) else 'background: #fff;'
            self.alarm_flag_1_15.style = 'background: #f00;' if event.registers[5] & (1 << 15) else 'background: #fff;'

            self.alarm_flag_2_0.style = 'background: #f00;' if event.registers[6] & (1 << 0) else 'background: #fff;'
            self.alarm_flag_2_1.style = 'background: #ff0;' if event.registers[6] & (1 << 1) else 'background: #fff;'
            self.alarm_flag_2_2.style = 'background: #ff0;' if event.registers[6] & (1 << 2) else 'background: #fff;'
            self.alarm_flag_2_3.style = 'background: #ff0;' if event.registers[6] & (1 << 3) else 'background: #fff;'
            self.alarm_flag_2_4.style = 'background: #f00;' if event.registers[6] & (1 << 4) else 'background: #fff;'
            self.alarm_flag_2_5.style = 'background: #f00;' if event.registers[6] & (1 << 5) else 'background: #fff;'
            self.alarm_flag_2_6.style = 'background: #ff0;' if event.registers[6] & (1 << 6) else 'background: #fff;'

            self._nevents += 1
