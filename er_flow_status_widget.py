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

    @relay.connect('keys_info')  # note that we connect to relay
    def _push_info(self, *events):

        if not self.session.status:
            return relay.disconnect('keys_info:' + self.id)
        self.emit('keys_info', events[-1])

    class JS:

        def init(self):

            super().init()
            self._nevents = 0
            
        @event.connect('!keys_info')
        def _update_info(self, *events):

            event = events[-1]

            self.manifold_intake_flow_rate.text = '%f' % event.keys2_data[30]
            self.manifold_intake_temperature.text = '%f' % event.keys2_data[31].toFixed(2)

            self._nevents += 1
