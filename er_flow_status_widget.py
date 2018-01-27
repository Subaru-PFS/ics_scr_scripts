from flexx import ui, event

from ipc_relay import relay


class ERFlowStatusWidget(ui.GroupWidget):

    def init(self):

        self.title = 'Electronics Rack Coolant Flow Status'

        with ui.VBox():
            with ui.HBox():
                ui.Label(text='', flex=1)
                ui.Label(text='Flow Rate (&#8467;/m)', style='width: 195px;')
                ui.Label(text='Temperature (&#8451;)', style='width: 195px;')
            with ui.HBox():
                ui.Label(text='Manifold Intake', flex=1)
                self.manifold_intake_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_intake_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Manifold Return 1', flex=1)
                self.manifold_return_1_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_return_1_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Manifold Return 2', flex=1)
                self.manifold_return_2_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_return_2_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Manifold Return 3', flex=1)
                self.manifold_return_3_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_return_3_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Manifold Return 4', flex=1)
                self.manifold_return_4_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_return_4_temperature = ui.LineEdit(text='', disabled=True)
            with ui.HBox():
                ui.Label(text='Manifold Return 5', flex=1)
                self.manifold_return_5_flow_rate = ui.LineEdit(text='', disabled=True)
                self.manifold_return_5_temperature = ui.LineEdit(text='', disabled=True)

    @relay.connect('keys2_info')  # note that we connect to relay
    def _push_info(self, *events):

        if not self.session.status:
            return relay.disconnect('keys2_info:' + self.id)
        self.emit('keys2_info', events[-1])

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!keys2_info')
        def _update_info(self, *events):

            event = events[-1]

            self.manifold_intake_flow_rate.text = '%f' % event.keys2[28]
            self.manifold_intake_temperature.text = '%f' % event.keys2[29].toFixed(2)
            self.manifold_return_1_flow_rate.text = '%f' % event.keys2[30]
            self.manifold_return_1_temperature.text = '%f' % event.keys2[31].toFixed(2)
            self.manifold_return_2_flow_rate.text = '%f' % event.keys2[32]
            self.manifold_return_2_temperature.text = '%f' % event.keys2[33].toFixed(2)
            self.manifold_return_3_flow_rate.text = '%f' % event.keys2[34]
            self.manifold_return_3_temperature.text = '%f' % event.keys2[35].toFixed(2)
            self.manifold_return_4_flow_rate.text = '%f' % event.keys2[36]
            self.manifold_return_4_temperature.text = '%f' % event.keys2[37].toFixed(2)
            self.manifold_return_5_flow_rate.text = '%f' % event.keys2[38]
            self.manifold_return_5_temperature.text = '%f' % event.keys2[39].toFixed(2)

            self._nevents += 1
