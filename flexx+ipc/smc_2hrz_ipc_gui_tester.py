from time import time
from flexx import app, ui, event

from ipc_relay import relay
from er_flow_status_widget import ERFlowStatusWidget
from smc1_plot_widget import SMC1PlotWidget
from smc1_control_widget import SMC1ControlWidget
from smc1_status_widget import SMC1StatusWidget
from smc1_alarm_widget import SMC1AlarmWidget
from smc1_lytron1_power_control_widget import SMC1Lytron1PowerControlWidget
from smc1_flow_control_widget import SMC1FlowControlWidget
from smc1_flow_status_widget import SMC1FlowStatusWidget
from smc2_plot_widget import SMC2PlotWidget
from smc2_control_widget import SMC2ControlWidget
from smc2_status_widget import SMC2StatusWidget
from smc2_alarm_widget import SMC2AlarmWidget
from smc2_lytron2_power_control_widget import SMC2Lytron2PowerControlWidget
from smc2_flow_control_widget import SMC2FlowControlWidget
from smc2_flow_status_widget import SMC2FlowStatusWidget
from process_plot_widget import ProcessPlotWidget
from process_control_widget import ProcessControlWidget
from process_control_weight_widget import ProcessControlWeightWidget
from process_status_widget import ProcessStatusWidget


class TemperatureControlSystem(ui.Widget):

    CSS = """
    .flx-Label {
        font-size: 12px;
    }
    """

    def init(self):

        self.style = 'width: 1700px; height: 1500px;'

        with ui.VBox():
            ui.Label(text='<h3>Prototype PFS Temperature Control System</h3>')
            self.info = ui.Label(text='...')
            with ui.HBox():
                with ui.VBox():
                    self.process_plot = ProcessPlotWidget()
                    self.process_control = ProcessControlWidget()
                    self.process_control_weight = ProcessControlWeightWidget()
                    self.process_status = ProcessStatusWidget()
                    ui.Widget(flex=1)
                    ERFlowStatusWidget()
                with ui.VBox():
                    self.smc1_plot = SMC1PlotWidget()
                    self.smc1_control = SMC1ControlWidget()
                    with ui.HBox():
                        self.smc1_status = SMC1StatusWidget(flex=1)
                        self.smc1_alarm = SMC1AlarmWidget(flex=1)
                    SMC1FlowStatusWidget()
                    SMC1FlowControlWidget()
                    ui.Widget(flex=1)
                    SMC1Lytron1PowerControlWidget()
                    SMC2Lytron2PowerControlWidget()
                with ui.VBox():
                    self.smc2_plot = SMC2PlotWidget()
                    self.smc2_control = SMC2ControlWidget()
                    with ui.HBox():
                        self.smc2_status = SMC2StatusWidget(flex=1)
                        self.smc2_alarm = SMC2AlarmWidget(flex=1)
                    SMC2FlowStatusWidget()
                    SMC2FlowControlWidget()

    @relay.connect('system_status')  # note that we connect to relay
    def _push_system_status(self, *events):

        if not self.session.status:
            return relay.disconnect('system_status:' + self.id)
        self.emit('system_status', events[-1])

    @relay.connect('tcs_status')  # note that we connect to relay
    def _push_tcs_status(self, *events):

        if not self.session.status:
            return relay.disconnect('tcs_status:' + self.id)
        self.emit('tcs_status', events[-1])

    class JS:

        def init(self):

            super().init()
            self.start_time = time()

            self._nevents = 0
            
        @event.connect('!system_status')
        def _update_system_status(self, *events):

            event = events[-1]

            n = event.sessions, event.total_sessions
            line1 = 'There is %d connected client.<br />' % n[0] if n[0] < 2 else 'There are %i connected clients.<br />' % n[0]
            line2 = 'And in total %i connection was served.<br />' % n[1] if n[1] < 2 else 'And in total %i connections were served.<br />' % n[1]
            self.info.text = line1 + line2
            
            self._nevents += 1

        @event.connect('!tcs_status')
        def _update_tcs_status(self, *events):

            event = events[-1]

            if self.process_control.system_state == 2:
                self.smc1_control.sv.disabled = True
                self.smc1_control.run_button.disabled = True
                self.smc1_control.stop_button.disabled = True
                self.smc1_control.run_button.style = 'opacity: 0.2;'
                self.smc1_control.stop_button.style = 'opacity: 0.2;'
            elif self.process_control.system_state == 1:
                self.smc1_control.sv.disabled = False
                self.smc1_control.run_button.disabled = False
                self.smc1_control.stop_button.disabled = False
                self.smc1_control.run_button.style = 'opacity: 1.0;'
                self.smc1_control.stop_button.style = 'opacity: 1.0;'
            
            self._nevents += 1


if __name__ == '__main__':

    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--server-address', metavar='<server_address>', default='localhost')
    parser.add_argument('--server-port', metavar='<server_port>', type=int, default=44444)
    args, _ = parser.parse_known_args()
    app.create_server(host=args.server_address, port=args.server_port, new_loop=True)
    app.serve(TemperatureControlSystem)
    # m = app.launch(TemperatureControlSystem)  # for use during development
    app.start()
