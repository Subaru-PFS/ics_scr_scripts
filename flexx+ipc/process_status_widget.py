from flexx import ui, event

from ipc_relay import relay
from scr_sps_tcs_config import config


class ProcessStatusWidget(ui.GroupWidget):

    def init(self):

        self.title = 'SCR Temperature Status'

        with ui.VBox():
            with ui.HBox():
                ui.Label(text='', flex=1)
                with ui.VBox():
                    ui.Label(text='TC 1 (&#8451;)')
                    self.thermometer_1_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)
                with ui.VBox():
                    ui.Label(text='TC 2 (&#8451;)')
                    self.thermometer_2_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)
                with ui.VBox():
                    ui.Label(text='TC 3 (&#8451;)')
                    self.thermometer_3_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)
                with ui.VBox():
                    ui.Label(text='TC 4 (&#8451;)')
                    self.thermometer_4_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)
            with ui.HBox():
                ui.Label(text='', flex=1)
                with ui.VBox():
                    ui.Label(text='TC 5 (&#8451;)')
                    self.thermometer_5_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)
                with ui.VBox():
                    ui.Label(text='TC 6 (&#8451;)')
                    self.thermometer_6_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)
                with ui.VBox():
                    ui.Label(text='TC 7 (&#8451;)')
                    self.thermometer_7_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)
                with ui.VBox():
                    ui.Label(text='TC 8 (&#8451;)')
                    self.thermometer_8_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)
            with ui.HBox():
                ui.Label(text='', flex=1)
                with ui.VBox():
                    ui.Label(text='TC 9 (&#8451;)')
                    self.thermometer_9_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)
                with ui.VBox():
                    ui.Label(text='TC 10 (&#8451;)')
                    self.thermometer_10_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)
                with ui.VBox():
                    ui.Label(text='TC 11 (&#8451;)')
                    self.thermometer_11_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)
                with ui.VBox():
                    ui.Label(text='TC 12 (&#8451;)')
                    self.thermometer_12_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)
            with ui.HBox():
                ui.Label(text='', flex=1)
                with ui.VBox():
                    ui.Label(text='TC 13 (&#8451;)')
                    self.thermometer_13_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)
                with ui.VBox():
                    ui.Label(text='TC 14 (&#8451;)')
                    self.thermometer_14_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)
                with ui.VBox():
                    ui.Label(text='TC 15 (&#8451;)')
                    self.thermometer_15_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)
                with ui.VBox():
                    ui.Label(text='TC 16 (&#8451;)')
                    self.thermometer_16_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)
            with ui.HBox():
                ui.Label(text='', flex=1)
                with ui.VBox():
                    ui.Label(text='TC 17 (&#8451;)')
                    self.thermometer_17_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)
                with ui.VBox():
                    ui.Label(text='TC 18 (&#8451;)')
                    self.thermometer_18_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)
                with ui.VBox():
                    ui.Label(text='TC 19 (&#8451;)')
                    self.thermometer_19_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)
                with ui.VBox():
                    ui.Label(text='TC 20 (&#8451;)')
                    self.thermometer_20_temperature = ui.LineEdit(text='', style='width: 95px;', disabled=True)


    @relay.connect('keys3_status')  # note that we connect to relay
    def _push_keys3_status(self, *events):

        if not self.session.status:
            return relay.disconnect('keys3_status:' + self.id)
        self.emit('keys3_status', events[-1])

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!keys3_status')
        def _update_keys3_status(self, *events):

            event = events[-1]

            self.thermometer_1_temperature.text = '%f' % event.data[config.scr.thermometer_1.channel - 1].toFixed(2)
            self.thermometer_2_temperature.text = '%f' % event.data[config.scr.thermometer_2.channel - 1].toFixed(2)
            self.thermometer_3_temperature.text = '%f' % event.data[config.scr.thermometer_3.channel - 1].toFixed(2)
            self.thermometer_4_temperature.text = '%f' % event.data[config.scr.thermometer_4.channel - 1].toFixed(2)
            self.thermometer_5_temperature.text = '%f' % event.data[config.scr.thermometer_5.channel - 1].toFixed(2)
            self.thermometer_6_temperature.text = '%f' % event.data[config.scr.thermometer_6.channel - 1].toFixed(2)
            self.thermometer_7_temperature.text = '%f' % event.data[config.scr.thermometer_7.channel - 1].toFixed(2)
            self.thermometer_8_temperature.text = '%f' % event.data[config.scr.thermometer_8.channel - 1].toFixed(2)
            self.thermometer_9_temperature.text = '%f' % event.data[config.scr.thermometer_9.channel - 1].toFixed(2)
            self.thermometer_10_temperature.text = '%f' % event.data[config.scr.thermometer_10.channel - 1].toFixed(2)
            self.thermometer_11_temperature.text = '%f' % event.data[config.scr.thermometer_11.channel - 1].toFixed(2)
            self.thermometer_12_temperature.text = '%f' % event.data[config.scr.thermometer_12.channel - 1].toFixed(2)
            self.thermometer_13_temperature.text = '%f' % event.data[config.scr.thermometer_13.channel - 1].toFixed(2)
            self.thermometer_14_temperature.text = '%f' % event.data[config.scr.thermometer_14.channel - 1].toFixed(2)
            self.thermometer_15_temperature.text = '%f' % event.data[config.scr.thermometer_15.channel - 1].toFixed(2)
            self.thermometer_16_temperature.text = '%f' % event.data[config.scr.thermometer_16.channel - 1].toFixed(2)
            self.thermometer_17_temperature.text = '%f' % event.data[config.scr.thermometer_17.channel - 1].toFixed(2)
            self.thermometer_18_temperature.text = '%f' % event.data[config.scr.thermometer_18.channel - 1].toFixed(2)
            self.thermometer_19_temperature.text = '%f' % event.data[config.scr.thermometer_19.channel - 1].toFixed(2)
            self.thermometer_20_temperature.text = '%f' % event.data[config.scr.thermometer_20.channel - 1].toFixed(2)

            self._nevents += 1
