from flexx import ui, event

from ipc_relay import relay
from scr_sps_tcs_config import config


class ProcessControlWeightWidget(ui.GroupWidget):

    def init(self):

        self.title = 'SCR Temperature Sensor Weight'

        with ui.VBox():
            with ui.HBox():
                ui.Label(text='', flex=1)
                with ui.VBox():
                    ui.Label(text='TC 1', style='font-size: 12px;')
                    self.thermometer_1_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_1_weight.connect('submit', self._thermometer_1_weight_submitted)
                with ui.VBox():
                    ui.Label(text='TC 2', style='font-size: 12px;')
                    self.thermometer_2_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_2_weight.connect('submit', self._thermometer_2_weight_submitted)
                with ui.VBox():
                    ui.Label(text='TC 3', style='font-size: 12px;')
                    self.thermometer_3_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_3_weight.connect('submit', self._thermometer_3_weight_submitted)
                with ui.VBox():
                    ui.Label(text='TC 4', style='font-size: 12px;')
                    self.thermometer_4_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_4_weight.connect('submit', self._thermometer_4_weight_submitted)
            with ui.HBox():
                ui.Label(text='', flex=1)
                with ui.VBox():
                    ui.Label(text='TC 5', style='font-size: 12px;')
                    self.thermometer_5_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_5_weight.connect('submit', self._thermometer_5_weight_submitted)
                with ui.VBox():
                    ui.Label(text='TC 6', style='font-size: 12px;')
                    self.thermometer_6_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_6_weight.connect('submit', self._thermometer_6_weight_submitted)
                with ui.VBox():
                    ui.Label(text='TC 7', style='font-size: 12px;')
                    self.thermometer_7_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_7_weight.connect('submit', self._thermometer_7_weight_submitted)
                with ui.VBox():
                    ui.Label(text='TC 8', style='font-size: 12px;')
                    self.thermometer_8_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_8_weight.connect('submit', self._thermometer_8_weight_submitted)
            with ui.HBox():
                ui.Label(text='', flex=1)
                with ui.VBox():
                    ui.Label(text='TC 9', style='font-size: 12px;')
                    self.thermometer_9_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_9_weight.connect('submit', self._thermometer_9_weight_submitted)
                with ui.VBox():
                    ui.Label(text='TC 10', style='font-size: 12px;')
                    self.thermometer_10_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_10_weight.connect('submit', self._thermometer_10_weight_submitted)
                with ui.VBox():
                    ui.Label(text='TC 11', style='font-size: 12px;')
                    self.thermometer_11_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_11_weight.connect('submit', self._thermometer_11_weight_submitted)
                with ui.VBox():
                    ui.Label(text='TC 12', style='font-size: 12px;')
                    self.thermometer_12_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_12_weight.connect('submit', self._thermometer_12_weight_submitted)
            with ui.HBox():
                ui.Label(text='', flex=1)
                with ui.VBox():
                    ui.Label(text='TC 13', style='font-size: 12px;')
                    self.thermometer_13_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_13_weight.connect('submit', self._thermometer_13_weight_submitted)
                with ui.VBox():
                    ui.Label(text='TC 14', style='font-size: 12px;')
                    self.thermometer_14_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_14_weight.connect('submit', self._thermometer_14_weight_submitted)
                with ui.VBox():
                    ui.Label(text='TC 15', style='font-size: 12px;')
                    self.thermometer_15_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_15_weight.connect('submit', self._thermometer_15_weight_submitted)
                with ui.VBox():
                    ui.Label(text='TC 16', style='font-size: 12px;')
                    self.thermometer_16_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_16_weight.connect('submit', self._thermometer_16_weight_submitted)
            with ui.HBox():
                ui.Label(text='', flex=1)
                with ui.VBox():
                    ui.Label(text='TC 17', style='font-size: 12px;')
                    self.thermometer_17_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_17_weight.connect('submit', self._thermometer_17_weight_submitted)
                with ui.VBox():
                    ui.Label(text='TC 18', style='font-size: 12px;')
                    self.thermometer_18_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_18_weight.connect('submit', self._thermometer_18_weight_submitted)
                with ui.VBox():
                    ui.Label(text='TC 19', style='font-size: 12px;')
                    self.thermometer_19_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_19_weight.connect('submit', self._thermometer_19_weight_submitted)
                with ui.VBox():
                    ui.Label(text='TC 20', style='font-size: 12px;')
                    self.thermometer_20_weight = ui.LineEdit(text='', style='width: 95px;')
                    self.thermometer_20_weight.connect('submit', self._thermometer_20_weight_submitted)

    @relay.connect('tcs_status')  # note that we connect to relay
    def _push_tcs_status(self, *events):

        if not self.session.status:
            return relay.disconnect('tcs_status:' + self.id)
        self.emit('tcs_status', events[-1])

    def _thermometer_1_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_1_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_1_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_1_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 1, value))
        except ValueError:
            self.thermometer_1_weight.style = 'background-color: #ff0000;'

    def _thermometer_2_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_2_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_2_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_2_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 2, value))
        except ValueError:
            self.thermometer_2_weight.style = 'background-color: #ff0000;'

    def _thermometer_3_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_3_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_3_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_3_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 3, value))
        except ValueError:
            self.thermometer_3_weight.style = 'background-color: #ff0000;'

    def _thermometer_4_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_4_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_4_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_4_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 4, value))
        except ValueError:
            self.thermometer_4_weight.style = 'background-color: #ff0000;'

    def _thermometer_5_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_5_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_5_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_5_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 5, value))
        except ValueError:
            self.thermometer_5_weight.style = 'background-color: #ff0000;'

    def _thermometer_6_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_6_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_6_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_6_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 6, value))
        except ValueError:
            self.thermometer_6_weight.style = 'background-color: #ff0000;'

    def _thermometer_7_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_7_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_7_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_7_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 7, value))
        except ValueError:
            self.thermometer_7_weight.style = 'background-color: #ff0000;'

    def _thermometer_8_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_8_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_8_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_8_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 8, value))
        except ValueError:
            self.thermometer_8_weight.style = 'background-color: #ff0000;'

    def _thermometer_9_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_9_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_9_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_9_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 9, value))
        except ValueError:
            self.thermometer_9_weight.style = 'background-color: #ff0000;'

    def _thermometer_10_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_10_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_10_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_10_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 10, value))
        except ValueError:
            self.thermometer_10_weight.style = 'background-color: #ff0000;'

    def _thermometer_11_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_11_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_11_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_11_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 11, value))
        except ValueError:
            self.thermometer_11_weight.style = 'background-color: #ff0000;'

    def _thermometer_12_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_12_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_12_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_12_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 12, value))
        except ValueError:
            self.thermometer_12_weight.style = 'background-color: #ff0000;'

    def _thermometer_13_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_13_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_13_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_13_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 13, value))
        except ValueError:
            self.thermometer_13_weight.style = 'background-color: #ff0000;'

    def _thermometer_14_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_14_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_14_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_14_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 14, value))
        except ValueError:
            self.thermometer_14_weight.style = 'background-color: #ff0000;'

    def _thermometer_15_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_15_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_15_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_15_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 15, value))
        except ValueError:
            self.thermometer_15_weight.style = 'background-color: #ff0000;'

    def _thermometer_16_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_16_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_16_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_16_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 16, value))
        except ValueError:
            self.thermometer_16_weight.style = 'background-color: #ff0000;'

    def _thermometer_17_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_17_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_17_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_17_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 17, value))
        except ValueError:
            self.thermometer_17_weight.style = 'background-color: #ff0000;'

    def _thermometer_18_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_18_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_18_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_18_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 18, value))
        except ValueError:
            self.thermometer_18_weight.style = 'background-color: #ff0000;'

    def _thermometer_19_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_19_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_19_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_19_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 19, value))
        except ValueError:
            self.thermometer_19_weight.style = 'background-color: #ff0000;'

    def _thermometer_20_weight_submitted(self, *events):

        try:
            value = float(self.thermometer_20_weight.text)
            if value < 0.0 or 1.0 < value:
                self.thermometer_20_weight.style = 'background-color: #ff0000;'
            else:
                self.thermometer_20_weight.style = 'background-color: #ffffff;'
                relay.commands.put(('pid_set_process_value_weight', 20, value))
        except ValueError:
            self.thermometer_20_weight.style = 'background-color: #ff0000;'

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!tcs_status')
        def _update_tcs_status(self, *events):

            event = events[-1]

            if not self._nevents:
                self.thermometer_1_weight.text = '%f' % event.process_value_weights[1 - 1].toFixed(4)
                self.thermometer_2_weight.text = '%f' % event.process_value_weights[2 - 1].toFixed(4)
                self.thermometer_3_weight.text = '%f' % event.process_value_weights[3 - 1].toFixed(4)
                self.thermometer_4_weight.text = '%f' % event.process_value_weights[4 - 1].toFixed(4)
                self.thermometer_5_weight.text = '%f' % event.process_value_weights[5 - 1].toFixed(4)
                self.thermometer_6_weight.text = '%f' % event.process_value_weights[6 - 1].toFixed(4)
                self.thermometer_7_weight.text = '%f' % event.process_value_weights[7 - 1].toFixed(4)
                self.thermometer_8_weight.text = '%f' % event.process_value_weights[8 - 1].toFixed(4)
                self.thermometer_9_weight.text = '%f' % event.process_value_weights[9 - 1].toFixed(4)
                self.thermometer_10_weight.text = '%f' % event.process_value_weights[10 - 1].toFixed(4)
                self.thermometer_11_weight.text = '%f' % event.process_value_weights[11 - 1].toFixed(4)
                self.thermometer_12_weight.text = '%f' % event.process_value_weights[12 - 1].toFixed(4)
                self.thermometer_13_weight.text = '%f' % event.process_value_weights[13 - 1].toFixed(4)
                self.thermometer_14_weight.text = '%f' % event.process_value_weights[14 - 1].toFixed(4)
                self.thermometer_15_weight.text = '%f' % event.process_value_weights[15 - 1].toFixed(4)
                self.thermometer_16_weight.text = '%f' % event.process_value_weights[16 - 1].toFixed(4)
                self.thermometer_17_weight.text = '%f' % event.process_value_weights[17 - 1].toFixed(4)
                self.thermometer_18_weight.text = '%f' % event.process_value_weights[18 - 1].toFixed(4)
                self.thermometer_19_weight.text = '%f' % event.process_value_weights[19 - 1].toFixed(4)
                self.thermometer_20_weight.text = '%f' % event.process_value_weights[20 - 1].toFixed(4)

            self._nevents += 1
