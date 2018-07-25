from flexx import ui, event

from ipc_relay import relay


class ProcessControlWidget(ui.GroupWidget):

    def init(self):

        self.title = 'SCR Temperature Control'

        self.timestamp = 0
        self.system_state = 0

        with ui.VBox():
            with ui.HBox():
                with ui.VBox(flex=1):
                    self.run_button = ui.Button(text='Run', flex=(1, 1))
                    self.run_button.connect('mouse_down', self._run_button_clicked)
                with ui.VBox(flex=1):
                    self.stop_button = ui.Button(text='Stop', flex=(1, 1))
                    self.stop_button.connect('mouse_down', self._stop_button_clicked)
                with ui.VBox():
                    ui.Label(text='SV (&#8451;)')
                    self.setpoint_value = ui.LineEdit(text='')
                    self.setpoint_value.connect('submit', self._setpoint_value_submitted)
                with ui.VBox():
                    ui.Label(text='PV (&#8451;)')
                    self.process_value = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                with ui.VBox(flex=1, spacing=-1):
                    self.run_flag = ui.Label(text='&nbsp;Run', style='border: solid 1px;')
                    self.ready_flag = ui.Label(text='&nbsp;Ready', style='border: solid 1px;')
                    ui.Widget(flex=1)
                with ui.VBox():
                    ui.Label(text='SV Offset (&#8451;)')
                    self.offset_value = ui.LineEdit(text='')
                    self.offset_value.connect('submit', self._offset_value_submitted)
                with ui.VBox():
                    ui.Label(text='CV (&#8451;)')
                    self.control_value = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Widget(flex=1)
                with ui.VBox():
                    ui.Label(text='Proportional Gain')
                    self.proportional_gain = ui.LineEdit(text='')
                    self.proportional_gain.connect('submit', self._proportional_gain_submitted)
                with ui.VBox():
                    ui.Label(text='Integral Gain')
                    self.integral_gain = ui.LineEdit(text='')
                    self.integral_gain.connect('submit', self._integral_gain_submitted)
            with ui.HBox():
                ui.Widget(flex=1)
                with ui.VBox():
                    ui.Label(text='Derivative Gain')
                    self.derivative_gain = ui.LineEdit(text='')
                    self.derivative_gain.connect('submit', self._derivative_gain_submitted)
                with ui.VBox():
                    ui.Label(text='Back Calculation Gain')
                    self.back_calculation_gain = ui.LineEdit(text='')
                    self.back_calculation_gain.connect('submit', self._back_calculation_gain_submitted)
            with ui.HBox():
                ui.Widget(flex=1)
                with ui.VBox():
                    ui.Label(text='Integral Limit (&#8451;)')
                    self.integral_limit = ui.LineEdit(text='')
                    self.integral_limit.connect('submit', self._integral_limit_submitted)
                with ui.VBox():
                    ui.Label(text='Control Limt (&#8451;)')
                    self.control_limit = ui.LineEdit(text='')
                    self.control_limit.connect('submit', self._control_limit_submitted)
            with ui.HBox():
                ui.Widget(flex=1)
                with ui.VBox():
                    ui.Label(text='Hysteresis (&#8451;)')
                    self.control_hysteresis = ui.LineEdit(text='')
                    self.control_hysteresis.connect('submit', self._control_hysteresis_submitted)
                with ui.VBox():
                    ui.Label(text='Sampling Interval (s)')
                    self.sampling_interval = ui.LineEdit(text='')
                    self.sampling_interval.connect('submit', self._sampling_interval_submitted)

    @relay.connect('tcs_status')  # note that we connect to relay
    def _push_tcs_status(self, *events):

        if not self.session.status:
            return relay.disconnect('tcs_status:' + self.id)
        self.emit('tcs_status', events[-1])

    def _run_button_clicked(self, *events):

        relay.commands.put(('pid_run', ))

    def _stop_button_clicked(self, *events):

        relay.commands.put(('pid_stop', ))

    def _setpoint_value_submitted(self, *events):

        try:
            value = float(self.setpoint_value.text)
            if value < -5 or 25 < value:
                self.setpoint_value.style = 'background-color: #ff0000;'
            else:
                self.setpoint_value.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_setpoint_value', value))
        except ValueError:
            self.setpoint_value.style = 'background-color: #ff0000;'

    def _offset_value_submitted(self, *events):

        try:
            value = float(self.offset_value.text)
            if value < -5 or 25 < value:
                self.offset_value.style = 'background-color: #ff0000;'
            else:
                self.offset_value.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_offset_value', value))
        except ValueError:
            self.offset_value.style = 'background-color: #ff0000;'

    def _proportional_gain_submitted(self, *events):

        try:
            value = float(self.proportional_gain.text)
            if value < 0:
                self.proportional_gain.style = 'background-color: #ff0000;'
            else:
                self.proportional_gain.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_proportional_gain', value))
        except ValueError:
            self.proportional_gain.style = 'background-color: #ff0000;'

    def _integral_gain_submitted(self, *events):

        try:
            value = float(self.integral_gain.text)
            if value < 0:
                self.integral_gain.style = 'background-color: #ff0000;'
            else:
                self.integral_gain.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_integral_gain', value))
        except ValueError:
            self.integral_gain.style = 'background-color: #ff0000;'

    def _derivative_gain_submitted(self, *events):

        try:
            value = float(self.derivative_gain.text)
            if value < 0:
                self.derivative_gain.style = 'background-color: #ff0000;'
            else:
                self.derivative_gain.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_derivative_gain', value))
        except ValueError:
            self.derivative_gain.style = 'background-color: #ff0000;'

    def _integral_limit_submitted(self, *events):

        try:
            value = float(self.integral_limit.text)
            if value < 0:
                self.integral_limit.style = 'background-color: #ff0000;'
            else:
                self.integral_limit.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_integral_limit', value))
        except ValueError:
            self.integral_limit.style = 'background-color: #ff0000;'

    def _back_calculation_gain_submitted(self, *events):

        try:
            value = float(self.back_calculation_gain.text)
            if value < 0:
                self.back_calculation_gain.style = 'background-color: #ff0000;'
            else:
                self.back_calculation_gain.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_back_calculation_gain', value))
        except ValueError:
            self.back_calculation_gain.style = 'background-color: #ff0000;'

    def _control_limit_submitted(self, *events):

        try:
            value = float(self.control_limit.text)
            if value < 0:
                self.control_limit.style = 'background-color: #ff0000;'
            else:
                self.control_limit.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_control_limit', value))
        except ValueError:
            self.control_limit.style = 'background-color: #ff0000;'

    def _control_hysteresis_submitted(self, *events):

        try:
            value = float(self.control_hysteresis.text)
            if value < 0:
                self.control_hysteresis.style = 'background-color: #ff0000;'
            else:
                self.control_hysteresis.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_control_hysteresis', value))
        except ValueError:
            self.control_hysteresis.style = 'background-color: #ff0000;'

    def _sampling_interval_submitted(self, *events):

        try:
            value = int(self.sampling_interval.text)
            if value < 0:
                self.sampling_interval.style = 'background-color: #ff0000;'
            else:
                self.sampling_interval.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_sampling_interval', value))
        except ValueError:
            self.sampling_interval.style = 'background-color: #ff0000;'

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!tcs_status')
        def _update_tcs_status(self, *events):

            event = events[-1]

            self.timestamp = event.timestamp
            self.system_state = event.system_state
            self.run_flag.style = 'background-color: #00ff00;' if event.system_state == 2 else 'background-color: #ffffff;'
            self.process_value.text = '%f' % event.process_value.toFixed(2)
            self.control_value.text = '%f' % event.control_value.toFixed(2)
            if not self._nevents:
                self.setpoint_value.text = '%f' % event.setpoint_value
                self.offset_value.text = '%f' % event.offset_value
                self.proportional_gain.text = '%f' % event.proportional_gain
                self.integral_gain.text = '%f' % event.integral_gain
                self.derivative_gain.text = '%f' % event.derivative_gain
                self.back_calculation_gain.text = '%f' % event.back_calculation_gain
                self.integral_limit.text = '%f' % event.integral_limit
                self.control_limit.text = '%f' % event.control_limit
                self.control_hysteresis.text = '%f' % event.control_hysteresis
                self.sampling_interval.text = '%f' % event.sampling_interval

            self._nevents += 1
