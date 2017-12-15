from time import time
from flexx import app, ui, event

# Modifed version of flexx.ui.PlotWidget
from plotwidget import PlotWidget

import argparse
import atexit
import queue
import sys

import keysight_34972a_34901a_ipc
import smc_hrz_ipc
import smc_ccs_ipc

nsamples = 100


class Relay(event.HasEvents):

    def __init__(self):

        super().__init__()

        parser = argparse.ArgumentParser()
        parser.add_argument('--keysight1-device', metavar='<keysight1_device>', default='keysight1')
        parser.add_argument('--keysight2-device', metavar='<keysight2_device>', default='keysight2')
        parser.add_argument('--smc1-device', metavar='<smc1_device>', default='smc1')
        parser.add_argument('--smc2-device', metavar='<smc2_device>', default='smc2')
        parser.add_argument('--ccs-device', metavar='<ccs_device>', default='ccs')
        args = parser.parse_args()

        self.keysight1_proxy = keysight_34972a_34901a_ipc.DAQIPC(args.keysight1_device)
        #self.keysight2_proxy = keysight_34972a_34901a_ipc.DAQIPC(args.keysight2_device)
        self.smc1_proxy = smc_hrz_ipc.HRZIPC(args.smc1_device)
        self.smc2_proxy = smc_hrz_ipc.HRZIPC(args.smc2_device)
        self.ccs_proxy = smc_ccs_ipc.CCSIPC(args.ccs_device)
        self.commands = queue.Queue()

        app.manager.connect(self._set_n_connections, 'connections_changed')
        self._set_n_connections()
        self.refresh()

    def _exit_handler(self):

        pass

    def _set_n_connections(self, *events):

        n = 0
        for name in app.manager.get_app_names():
            proxies = app.manager.get_connections(name)
            n += len(proxies)
        self._n_connections = n
        #self.system_info()

    @event.emitter
    def system_info(self):

        while not self.commands.empty():
            command = self.commands.get()
            print('command %s received' % str(command))
            if command[0] == 'pid_run':
                print('ccs: run_start')
                command = smc_ccs_ipc.CCSCommand(smc_ccs_ipc.CCSCommandId.RUN_START, 0, 0.0)
                self.ccs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_stop':
                print('ccs: run_stop')
                command = smc_ccs_ipc.CCSCommand(smc_ccs_ipc.CCSCommandId.RUN_STOP, 0, 0.0)
                self.ccs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_setpoint_value_change':
                print('ccs: setpoint_value(%f)' % command[1])
                command = smc_ccs_ipc.CCSCommand(smc_ccs_ipc.CCSCommandId.SETPOINT_VALUE, 0, command[1])
                self.ccs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_offset_value_change':
                print('ccs: offset_value(%f)' % command[1])
                command = smc_ccs_ipc.CCSCommand(smc_ccs_ipc.CCSCommandId.OFFSET_VALUE, 0, command[1])
                self.ccs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_proportional_gain_change':
                print('ccs: proportional_gain(%f)' % command[1])
                command = smc_ccs_ipc.CCSCommand(smc_ccs_ipc.CCSCommandId.PROPORTIONAL_GAIN, 0, command[1])
                self.ccs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_integral_gain_change':
                print('ccs: integral_gain(%f)' % command[1])
                command = smc_ccs_ipc.CCSCommand(smc_ccs_ipc.CCSCommandId.INTEGRAL_GAIN, 0, command[1])
                self.ccs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_derivative_gain_change':
                print('ccs: derivative_gain(%f)' % command[1])
                command = smc_ccs_ipc.CCSCommand(smc_ccs_ipc.CCSCommandId.DERIVATIVE_GAIN, 0, command[1])
                self.ccs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_integral_limit_change':
                print('ccs: integral_limit(%f)' % command[1])
                command = smc_ccs_ipc.CCSCommand(smc_ccs_ipc.CCSCommandId.INTEGRAL_LIMIT, 0, command[1])
                self.ccs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_back_calculation_gain_change':
                print('ccs: back_calculation_gain(%f)' % command[1])
                command = smc_ccs_ipc.CCSCommand(smc_ccs_ipc.CCSCommandId.BACK_CALCULATION_GAIN, 0, command[1])
                self.ccs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_control_limit_change':
                print('ccs: control_limit(%f)' % command[1])
                command = smc_ccs_ipc.CCSCommand(smc_ccs_ipc.CCSCommandId.CONTROL_LIMIT, 0, command[1])
                self.ccs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_control_hysteresis_change':
                print('ccs: control_hysteresis(%f)' % command[1])
                command = smc_ccs_ipc.CCSCommand(smc_ccs_ipc.CCSCommandId.CONTROL_HYSTERESIS, 0, command[1])
                self.ccs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_sampling_interval_change':
                print('ccs: sampling_interval(%d)' % command[1])
                command = smc_ccs_ipc.CCSCommand(smc_ccs_ipc.CCSCommandId.SAMPLING_INTERVAL, command[1], 0.0)
                self.ccs_proxy.enqueue_command(command, 0)
            elif command[0] == 'smc1_run':
                print('smc1: run_start')
                command = smc_hrz_ipc.HRZCommand(smc_hrz_ipc.HRZCommandId.RUN_START, 0)
                self.smc1_proxy.enqueue_command(command, 0)
            elif command[0] == 'smc1_stop':
                print('smc1: run_stop')
                command = smc_hrz_ipc.HRZCommand(smc_hrz_ipc.HRZCommandId.RUN_STOP, 0)
                self.smc1_proxy.enqueue_command(command, 0)
            elif command[0] == 'smc1_sv_change':
                print('smc1: set_temperature(%d)' % round(command[1] * 10))
                command = smc_hrz_ipc.HRZCommand(smc_hrz_ipc.HRZCommandId.SET_TEMPERATURE, round(command[1] * 10))
                self.smc1_proxy.enqueue_command(command, 0)
            elif command[0] == 'smc2_run':
                print('smc2: run_start')
                command = smc_hrz_ipc.HRZCommand(smc_hrz_ipc.HRZCommandId.RUN_START, 0)
                self.smc2_proxy.enqueue_command(command, 0)
            elif command[0] == 'smc2_stop':
                print('smc2: run_stop')
                command = smc_hrz_ipc.HRZCommand(smc_hrz_ipc.HRZCommandId.RUN_STOP, 0)
                self.smc2_proxy.enqueue_command(command, 0)
            elif command[0] == 'smc2_sv_change':
                print('smc2: set_temperature(%d)' % round(command[1] * 10))
                command = smc_hrz_ipc.HRZCommand(smc_hrz_ipc.HRZCommandId.SET_TEMPERATURE, round(command[1] * 10))
                self.smc2_proxy.enqueue_command(command, 0)

        return dict(
            sessions=self._n_connections,
            total_sessions=app.manager.total_sessions,
            keysight1_data=self.keysight1_proxy.copy_data().readings,
            #keysight2_data=self.keysight2_proxy.copy_data().readings,
            smc1_registers=self.smc1_proxy.copy_data().registers,
            smc2_registers=self.smc2_proxy.copy_data().registers,
            ccs_process_value=self.ccs_proxy.copy_data().process_value,
            ccs_setpoint_value=self.ccs_proxy.copy_data().setpoint_value,
            ccs_offset_value=self.ccs_proxy.copy_data().offset_value,
            ccs_control_value=self.ccs_proxy.copy_data().control_value,
            ccs_proportional_gain=self.ccs_proxy.copy_data().proportional_gain,
            ccs_integral_gain=self.ccs_proxy.copy_data().integral_gain,
            ccs_derivative_gain=self.ccs_proxy.copy_data().derivative_gain,
            ccs_integral_limit=self.ccs_proxy.copy_data().integral_limit,
            ccs_back_calculation_gain=self.ccs_proxy.copy_data().back_calculation_gain,
            ccs_control_limit=self.ccs_proxy.copy_data().control_limit,
            ccs_control_hysteresis=self.ccs_proxy.copy_data().control_hysteresis,
            ccs_sampling_interval=self.ccs_proxy.copy_data().sampling_interval,
            ccs_system_state=self.ccs_proxy.copy_data().system_state,
        )

    def refresh(self):

        try:
            self.system_info()
        except Exception as e:
            print('Relay.refresh: system_info: %s' % e)

        app.call_later(1, self.refresh)


# Create global relay
relay = Relay()


class TemperatureControlSystem(ui.Widget):

    def init(self):

        hrz_status_flag_1_labels = [
            '[00] Run',
            '[01] Fault',
            '[02] Warning',
            None,
            None,
            '[05] Remote',
            None,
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

        self.style = 'width: 1700px; height: 1500px;'

        with ui.HBox():
            with ui.VBox():
                ui.Label(text='<h3>Laboratory Temperature Control System</h3>')
                self.info = ui.Label(text='...')

                if app.current_server().serving[0] == 'localhost':
                    # Don't do this for a public server
                    self.button = ui.Button(text='Do some work')
                    self.button.connect('mouse_down', self._do_work)

                with ui.HBox():
                    ###########################################################
                    #
                    # Column 1: PID Controller
                    #
                    with ui.VBox():
                        self.pid_pv_plot = PlotWidget(
                            style='width: 480px; height: 240px;', xdata=[], ydata=[], marker_size=0, ylabel='TC', sync_props=False
                        )
                        self.pid_cv_plot = PlotWidget(
                            style='width: 480px; height: 240px;', xdata=[], ydata=[], marker_size=0, ylabel='CV', sync_props=False
                        )
                        with ui.GroupWidget(title='Process Control'):
                            with ui.HBox():
                                with ui.VBox():
                                    self.pid_run_button = ui.Button(text='Run', flex=(0, 1))
                                    self.pid_run_button.connect('mouse_down', self._pid_run_button_clicked)
                                with ui.VBox():
                                    self.pid_stop_button = ui.Button(text='Stop', flex=(0, 1))
                                    self.pid_stop_button.connect('mouse_down', self._pid_stop_button_clicked)
                                with ui.VBox():
                                    with ui.HBox():
                                        with ui.VBox():
                                            ui.Label(text='SV (&#8451;)')
                                            self.pid_setpoint_value = ui.LineEdit(text='')
                                            self.pid_setpoint_value.connect('submit', self._pid_setpoint_value_submitted)
                                        with ui.VBox():
                                            ui.Label(text='PV (&#8451;)')
                                            self.pid_process_value = ui.LineEdit(text='', disabled=True)
                                    with ui.HBox():
                                        with ui.VBox():
                                            ui.Label(text='SV Offset (&#8451;)')
                                            self.pid_offset_value = ui.LineEdit(text='')
                                            self.pid_offset_value.connect('submit', self._pid_offset_value_submitted)
                                        with ui.VBox():
                                            ui.Label(text='CV (&#8451;)')
                                            self.pid_control_value = ui.LineEdit(text='', disabled=True)
                                    with ui.HBox():
                                        with ui.VBox():
                                            ui.Label(text='Proportional Gain')
                                            self.pid_proportional_gain = ui.LineEdit(text='')
                                            self.pid_proportional_gain.connect('submit', self._pid_proportional_gain_submitted)
                                        with ui.VBox():
                                            ui.Label(text='Integral Gain')
                                            self.pid_integral_gain = ui.LineEdit(text='')
                                            self.pid_integral_gain.connect('submit', self._pid_integral_gain_submitted)
                                    with ui.HBox():
                                        with ui.VBox():
                                            ui.Label(text='Back Calculation Gain')
                                            self.pid_back_calculation_gain = ui.LineEdit(text='')
                                            self.pid_back_calculation_gain.connect('submit', self._pid_back_calculation_gain_submitted)
                                        with ui.VBox():
                                            ui.Label(text='Integral Limit (&#8451;)')
                                            self.pid_integral_limit = ui.LineEdit(text='')
                                            self.pid_integral_limit.connect('submit', self._pid_integral_limit_submitted)
                                    with ui.HBox():
                                        with ui.VBox():
                                            ui.Label(text='Control Limt (&#8451;)')
                                            self.pid_control_limit = ui.LineEdit(text='')
                                            self.pid_control_limit.connect('submit', self._pid_control_limit_submitted)
                                        with ui.VBox():
                                            ui.Label(text='Hysteresis (&#8451;)')
                                            self.pid_control_hysteresis = ui.LineEdit(text='')
                                            self.pid_control_hysteresis.connect('submit', self._pid_control_hysteresis_submitted)
                                    with ui.VBox():
                                        ui.Label(text='Sampling Interval (s)')
                                        self.pid_sampling_interval = ui.LineEdit(text='')
                                        self.pid_sampling_interval.connect('submit', self._pid_sampling_interval_submitted)
                        ui.Widget(flex=1)
                    ###########################################################
                    #
                    # Column 2: SMC Chiller 1
                    #
                    with ui.VBox():
                        #ui.Widget(flex=1)
                        self.smc1_pv_plot = PlotWidget(
                            style='width: 480px; height: 240px;',
                            xdata=[],
                            ydata=[],
                            marker_size=0,
                            ylabel='Chiller 1 PV',
                            sync_props=False
                        )
                        self.smc1_sv_plot = PlotWidget(
                            style='width: 480px; height: 240px;',
                            xdata=[],
                            ydata=[],
                            marker_size=0,
                            ylabel='Chiller 1 SV',
                            sync_props=False
                        )
                        with ui.GroupWidget(title='Chiller 1 Control'):
                            with ui.HBox():
                                with ui.VBox():
                                    self.smc1_run_button = ui.Button(text='Run', flex=(0, 1))
                                    self.smc1_run_button.connect('mouse_down', self._smc1_run_button_clicked)
                                with ui.VBox():
                                    self.smc1_stop_button = ui.Button(text='Stop', flex=(0, 1))
                                    self.smc1_stop_button.connect('mouse_down', self._smc1_stop_button_clicked)
                                with ui.VBox():
                                    with ui.HBox():
                                        with ui.VBox():
                                            with ui.HBox():
                                                ui.Label(text='SV', flex=0)
                                                ui.Label(text='(&#8451;)', flex=1)
                                            self.smc1_sv = ui.LineEdit(text='')
                                            self.smc1_sv.connect('submit', self._smc1_sv_submitted)
                                        with ui.VBox():
                                            with ui.HBox():
                                                ui.Label(text='PV', flex=0)
                                                ui.Label(text='(&#8451;)', flex=1)
                                            self.smc1_pv = ui.LineEdit(text='', disabled=True)
                        with ui.GroupWidget(title='Chiller 1 Status'):
                            for i in range(len(hrz_status_flag_1_labels)):
                                if hrz_status_flag_1_labels[i] is not None:
                                    setattr(
                                        self, 'smc1_status_flag_1_%d' % i,
                                        ui.Label(text=hrz_status_flag_1_labels[i], style='border: solid 1px;')
                                    )
                            with ui.HBox():
                                ui.Label(text='Discharging Temperature', flex=0)
                                ui.Label(text='(&#8451;)', flex=1)
                            self.smc1_fluid_discharging_temp = ui.LineEdit(text='', disabled=True)
                            with ui.HBox():
                                ui.Label(text='Discharging Flow Rate', flex=0)
                                self.smc1_fluid_discharging_flow_rate_unit = ui.Label(text='', flex=1)
                            self.smc1_fluid_discharging_flow_rate = ui.LineEdit(text='', disabled=True)
                            with ui.HBox():
                                ui.Label(text='Discharging Pressure', flex=0)
                                self.smc1_fluid_discharging_press_unit = ui.Label(text='', flex=1)
                            self.smc1_fluid_discharging_press = ui.LineEdit(text='', disabled=True)
                            with ui.HBox():
                                ui.Label(text='Set Temperature', flex=0)
                                ui.Label(text='(&#8451;)', flex=1)
                            self.smc1_fluid_set_temp = ui.LineEdit(text='', disabled=True)
                        with ui.GroupWidget(title='Chiller 1 Alarm'):
                            for i in range(len(hrz_alarm_flag_1_labels)):
                                if hrz_alarm_flag_1_labels[i] is not None:
                                    setattr(
                                        self, 'smc1_alarm_flag_1_%d' % i,
                                        ui.Label(text=hrz_alarm_flag_1_labels[i], style='border: solid 1px;')
                                    )
                            for i in range(len(hrz_alarm_flag_2_labels)):
                                if hrz_alarm_flag_2_labels[i] is not None:
                                    setattr(
                                        self, 'smc1_alarm_flag_2_%d' % i,
                                        ui.Label(text=hrz_alarm_flag_2_labels[i], style='border: solid 1px;')
                                    )
                    ###########################################################
                    #
                    # Column 3: SMC Chiller 2
                    #
                    with ui.VBox():
                        #ui.Widget(flex=1)
                        self.smc2_pv_plot = PlotWidget(
                            style='width: 480px; height: 240px;',
                            xdata=[],
                            ydata=[],
                            marker_size=0,
                            ylabel='Chiller 2 PV',
                            sync_props=False
                        )
                        self.smc2_sv_plot = PlotWidget(
                            style='width: 480px; height: 240px;',
                            xdata=[],
                            ydata=[],
                            marker_size=0,
                            ylabel='Chiller 2 SV',
                            sync_props=False
                        )
                        with ui.GroupWidget(title='Chiller 2 Control'):
                            with ui.HBox():
                                with ui.VBox():
                                    self.smc2_run_button = ui.Button(text='Run', flex=(0, 1))
                                    self.smc2_run_button.connect('mouse_down', self._smc2_run_button_clicked)
                                with ui.VBox():
                                    self.smc2_stop_button = ui.Button(text='Stop', flex=(0, 1))
                                    self.smc2_stop_button.connect('mouse_down', self._smc2_stop_button_clicked)
                                with ui.VBox():
                                    with ui.HBox():
                                        with ui.VBox():
                                            with ui.HBox():
                                                ui.Label(text='SV', flex=0)
                                                ui.Label(text='(&#8451;)', flex=1)
                                            self.smc2_sv = ui.LineEdit(text='')
                                            self.smc2_sv.connect('submit', self._smc2_sv_submitted)
                                        with ui.VBox():
                                            with ui.HBox():
                                                ui.Label(text='PV', flex=0)
                                                ui.Label(text='(&#8451;)', flex=1)
                                            self.smc2_pv = ui.LineEdit(text='', disabled=True)
                        with ui.GroupWidget(title='Chiller 2 Status'):
                            for i in range(len(hrz_status_flag_1_labels)):
                                if hrz_status_flag_1_labels[i] is not None:
                                    setattr(
                                        self, 'smc2_status_flag_1_%d' % i,
                                        ui.Label(text=hrz_status_flag_1_labels[i], style='border: solid 1px;')
                                    )
                            with ui.HBox():
                                ui.Label(text='Discharging Temperature', flex=0)
                                ui.Label(text='(&#8451;)', flex=1)
                            self.smc2_fluid_discharging_temp = ui.LineEdit(text='', disabled=True)
                            with ui.HBox():
                                ui.Label(text='Discharging Flow Rate', flex=0)
                                self.smc2_fluid_discharging_flow_rate_unit = ui.Label(text='', flex=1)
                            self.smc2_fluid_discharging_flow_rate = ui.LineEdit(text='', disabled=True)
                            with ui.HBox():
                                ui.Label(text='Discharging Pressure', flex=0)
                                self.smc2_fluid_discharging_press_unit = ui.Label(text='', flex=1)
                            self.smc2_fluid_discharging_press = ui.LineEdit(text='', disabled=True)
                            with ui.HBox():
                                ui.Label(text='Set Temperature', flex=0)
                                ui.Label(text='(&#8451;)', flex=1)
                            self.smc2_fluid_set_temp = ui.LineEdit(text='', disabled=True)
                        with ui.GroupWidget(title='Chiller 2 Alarm'):
                            for i in range(len(hrz_alarm_flag_1_labels)):
                                if hrz_alarm_flag_1_labels[i] is not None:
                                    setattr(
                                        self, 'smc2_alarm_flag_1_%d' % i,
                                        ui.Label(text=hrz_alarm_flag_1_labels[i], style='border: solid 1px;')
                                    )
                            for i in range(len(hrz_alarm_flag_2_labels)):
                                if hrz_alarm_flag_2_labels[i] is not None:
                                    setattr(
                                        self, 'smc2_alarm_flag_2_%d' % i,
                                        ui.Label(text=hrz_alarm_flag_2_labels[i], style='border: solid 1px;')
                                    )

                #
                ui.Widget(flex=1)

    @relay.connect('system_info')  # note that we connect to relay
    def _push_info(self, *events):

        if not self.session.status:
            return relay.disconnect('system_info:' + self.id)
        self.emit('system_info', events[-1])

    def _do_work(self, *events):

        etime = time() + len(events)
        while time() < etime:
            pass

    def _pid_run_button_clicked(self, *events):

        relay.commands.put(('pid_run', ))

    def _pid_stop_button_clicked(self, *events):

        relay.commands.put(('pid_stop', ))

    def _pid_setpoint_value_submitted(self, *events):

        try:
            value = float(self.pid_setpoint_value.text)
            if value < -5 or 25 < value:
                self.pid_setpoint_value.style = 'background: #f00;'
            else:
                self.pid_setpoint_value.style = 'background: #fff;'
                relay.commands.put(('pid_setpoint_value_change', value))
        except ValueError:
            self.pid_setpoint_value.style = 'background: #f00;'

    def _pid_offset_value_submitted(self, *events):

        try:
            value = float(self.pid_offset_value.text)
            if value < -5 or 25 < value:
                self.pid_offset_value.style = 'background: #f00;'
            else:
                self.pid_offset_value.style = 'background: #fff;'
                relay.commands.put(('pid_offset_value_change', value))
        except ValueError:
            self.pid_offset_value.style = 'background: #f00;'

    def _pid_proportional_gain_submitted(self, *events):

        try:
            value = float(self.pid_proportional_gain.text)
            if value < 0:
                self.pid_proportional_gain.style = 'background: #f00;'
            else:
                self.pid_proportional_gain.style = 'background: #fff;'
                relay.commands.put(('pid_proportional_gain_change', value))
        except ValueError:
            self.pid_proportional_gain.style = 'background: #f00;'

    def _pid_integral_gain_submitted(self, *events):

        try:
            value = float(self.pid_integral_gain.text)
            if value < 0:
                self.pid_integral_gain.style = 'background: #f00;'
            else:
                self.pid_integral_gain.style = 'background: #fff;'
                relay.commands.put(('pid_integral_gain_change', value))
        except ValueError:
            self.pid_integral_gain.style = 'background: #f00;'

    def _pid_integral_limit_submitted(self, *events):

        try:
            value = float(self.pid_integral_limit.text)
            if value < 0:
                self.pid_integral_limit.style = 'background: #f00;'
            else:
                self.pid_integral_limit.style = 'background: #fff;'
                relay.commands.put(('pid_integral_limit_change', value))
        except ValueError:
            self.pid_integral_limit.style = 'background: #f00;'

    def _pid_back_calculation_gain_submitted(self, *events):

        try:
            value = float(self.pid_back_calculation_gain.text)
            if value < 0:
                self.pid_back_calculation_gain.style = 'background: #f00;'
            else:
                self.pid_back_calculation_gain.style = 'background: #fff;'
                relay.commands.put(('pid_back_calculation_gain_change', value))
        except ValueError:
            self.pid_back_calculation_gain.style = 'background: #f00;'

    def _pid_control_limit_submitted(self, *events):

        try:
            value = float(self.pid_control_limit.text)
            if value < 0:
                self.pid_control_limit.style = 'background: #f00;'
            else:
                self.pid_control_limit.style = 'background: #fff;'
                relay.commands.put(('pid_control_limit_change', value))
        except ValueError:
            self.pid_control_limit.style = 'background: #f00;'

    def _pid_control_hysteresis_submitted(self, *events):

        try:
            value = float(self.pid_control_hysteresis.text)
            if value < 0:
                self.pid_control_hysteresis.style = 'background: #f00;'
            else:
                self.pid_control_hysteresis.style = 'background: #fff;'
                relay.commands.put(('pid_control_hysteresis_change', value))
        except ValueError:
            self.pid_control_hysteresis.style = 'background: #f00;'

    def _pid_sampling_interval_submitted(self, *events):

        try:
            value = int(self.pid_sampling_interval.text)
            if value < 0:
                self.pid_sampling_interval.style = 'background: #f00;'
            else:
                self.pid_sampling_interval.style = 'background: #fff;'
                relay.commands.put(('pid_sampling_interval_change', value))
        except ValueError:
            self.pid_sampling_interval.style = 'background: #f00;'

    def _smc1_run_button_clicked(self, *events):

        relay.commands.put(('smc1_run', ))

    def _smc1_stop_button_clicked(self, *events):

        relay.commands.put(('smc1_stop', ))

    def _smc2_run_button_clicked(self, *events):

        relay.commands.put(('smc2_run', ))

    def _smc2_stop_button_clicked(self, *events):

        relay.commands.put(('smc2_stop', ))

    def _smc1_sv_submitted(self, *events):

        try:
            value = float(self.smc1_sv.text)
            if value < -5 or 25 < value:
                self.smc1_sv.style = 'background: #f00;'
            else:
                self.smc1_sv.style = 'background: #fff;'
                relay.commands.put(('smc1_sv_change', value))
        except ValueError:
            self.smc1_sv.style = 'background: #f00;'

    def _smc2_sv_submitted(self, *events):

        try:
            value = float(self.smc2_sv.text)
            if value < -5 or 25 < value:
                self.smc2_sv.style = 'background: #f00;'
            else:
                self.smc2_sv.style = 'background: #fff;'
                relay.commands.put(('smc2_sv_change', value))
        except ValueError:
            self.smc2_sv.style = 'background: #f00;'

    class JS:

        nsamples = nsamples

        def init(self):

            super().init()
            self.start_time = time()

            self._nevents = 0
            
        @event.connect('!system_info')
        def _update_info(self, *events):

            ev = events[-1]

            n = ev.sessions, ev.total_sessions
            line1 = 'There is %d connected client.<br />' % n[0] if n[0] < 2 else 'There are %i connected clients.<br />' % n[0]
            line2 = 'And in total %i connection was served.<br />' % n[1] if n[1] < 2 else 'And in total %i connections were served.<br />' % n[1]
            self.info.text = line1 + line2

            def _rauto(vs, rmin=None, rmax=None):
                vmin = min(vs)
                vmax = max(vs)
                if rmin is not None and vmax - vmin < rmin:
                    vmin = (vmin + vmax - rmin) / 2.0
                    vmax = vmin + rmin
                if rmax is not None and vmax - vmin > rmax:
                    vmin = (vmin + vmax - rmax) / 2.0
                    vmax = vmin + rmax
                return (vmin, vmax)

            times = self.smc1_pv_plot.xdata.copy()
            times.append(time() - self.start_time)
            times = times[-self.nsamples:]

            self.smc1_pv_plot.xdata = times
            temps = self.smc1_pv_plot.ydata
            temps.append(ev.smc1_registers[0] / 10.0)
            temps = temps[-self.nsamples:]
            self.smc1_pv_plot.ydata = temps

            self.smc1_sv_plot.xdata = times
            temps = self.smc1_sv_plot.ydata
            temps.append(ev.smc1_registers[11] / 10.0)
            temps = temps[-self.nsamples:]
            self.smc1_sv_plot.ydata = temps

            self.smc2_pv_plot.xdata = times
            temps = self.smc2_pv_plot.ydata
            temps.append(ev.smc2_registers[0] / 10.0)
            temps = temps[-self.nsamples:]
            self.smc2_pv_plot.ydata = temps

            self.smc2_sv_plot.xdata = times
            temps = self.smc2_sv_plot.ydata
            temps.append(ev.smc2_registers[11] / 10.0)
            temps = temps[-self.nsamples:]
            self.smc2_sv_plot.ydata = temps

            self.pid_pv_plot.xdata = times
            temps = self.pid_pv_plot.ydata
            temps.append(ev.keysight1_data[0])
            temps = temps[-self.nsamples:]
            self.pid_pv_plot.ydata = temps

            self.pid_cv_plot.xdata = times
            temps = self.pid_cv_plot.ydata
            temps.append(ev.smc1_registers[11] / 10.0)
            temps = temps[-self.nsamples:]
            self.pid_cv_plot.ydata = temps

            # PID

            self.pid_process_value.text = '%f' % (ev.ccs_process_value).toFixed(2)
            self.pid_control_value.text = '%f' % (ev.ccs_control_value).toFixed(2)
            if not self._nevents:
                self.pid_setpoint_value.text = '%f' % (ev.ccs_setpoint_value)
                self.pid_offset_value.text = '%f' % (ev.ccs_offset_value)
                self.pid_proportional_gain.text = '%f' % (ev.ccs_proportional_gain)
                self.pid_integral_gain.text = '%f' % (ev.ccs_integral_gain)
                #self.pid_derivative_gain.text = '%f' % (ev.ccs_derivative_gain)
                self.pid_back_calculation_gain.text = '%f' % (ev.ccs_back_calculation_gain)
                self.pid_integral_limit.text = '%f' % (ev.ccs_integral_limit)
                self.pid_control_limit.text = '%f' % (ev.ccs_control_limit)
                self.pid_control_hysteresis.text = '%f' % (ev.ccs_control_hysteresis)
                self.pid_sampling_interval.text = '%f' % (ev.ccs_sampling_interval)

            # SMC1

            self.smc1_pv.text = '%f' % (ev.smc1_registers[0] / 10.0).toFixed(1)
            if not self._nevents:
                self.smc1_sv.text = '%f' % (ev.smc1_registers[11] / 10.0)

            self.smc1_fluid_discharging_temp.text = '%f' % (ev.smc1_registers[0] / 10.0).toFixed(1)
            #
            if ev.smc1_registers[4] & (1 << 3):
                self.smc1_fluid_discharging_flow_rate_unit.text = '(GPM)'
            else:
                self.smc1_fluid_discharging_flow_rate_unit.text = '(&#8467;/m)'
            self.smc1_fluid_discharging_flow_rate.text = '%f' % (ev.smc1_registers[1] / 10.0)
            #
            if ev.smc1_registers[4] & (1 << 4):
                self.smc1_fluid_discharging_press_unit.text = '(PSI)'
                self.smc1_fluid_discharging_press.text = '%d' % ev.smc1_registers[2]
            else:
                self.smc1_fluid_discharging_press_unit.text = '(MPa)'
                self.smc1_fluid_discharging_press.text = '%f' % (ev.smc1_registers[2] / 10.0)
            #
            self.smc1_fluid_set_temp.text = '%f' % (ev.smc1_registers[11] / 10.0).toFixed(1)

            self.smc1_status_flag_1_0.style = 'background: #0f0;' if ev.smc1_registers[4] & (1 << 0) else 'background: #fff;'
            self.smc1_status_flag_1_1.style = 'background: #f00;' if ev.smc1_registers[4] & (1 << 1) else 'background: #fff;'
            self.smc1_status_flag_1_2.style = 'background: #ff0;' if ev.smc1_registers[4] & (1 << 2) else 'background: #fff;'
            self.smc1_status_flag_1_5.style = 'background: #0f0;' if ev.smc1_registers[4] & (1 << 5) else 'background: #fff;'

            self.smc1_alarm_flag_1_0.style = 'background: #f00;' if ev.smc1_registers[5] & (1 << 0) else 'background: #fff;'
            self.smc1_alarm_flag_1_1.style = 'background: #f00;' if ev.smc1_registers[5] & (1 << 1) else 'background: #fff;'
            self.smc1_alarm_flag_1_2.style = 'background: #f00;' if ev.smc1_registers[5] & (1 << 2) else 'background: #fff;'
            self.smc1_alarm_flag_1_3.style = 'background: #f00;' if ev.smc1_registers[5] & (1 << 3) else 'background: #fff;'
            self.smc1_alarm_flag_1_4.style = 'background: #f00;' if ev.smc1_registers[5] & (1 << 4) else 'background: #fff;'
            self.smc1_alarm_flag_1_5.style = 'background: #ff0;' if ev.smc1_registers[5] & (1 << 5) else 'background: #fff;'
            self.smc1_alarm_flag_1_6.style = 'background: #ff0;' if ev.smc1_registers[5] & (1 << 6) else 'background: #fff;'
            self.smc1_alarm_flag_1_7.style = 'background: #f00;' if ev.smc1_registers[5] & (1 << 7) else 'background: #fff;'
            self.smc1_alarm_flag_1_8.style = 'background: #f00;' if ev.smc1_registers[5] & (1 << 8) else 'background: #fff;'
            self.smc1_alarm_flag_1_10.style = 'background: #ff0;' if ev.smc1_registers[5] & (1 << 10) else 'background: #fff;'
            self.smc1_alarm_flag_1_11.style = 'background: #f00;' if ev.smc1_registers[5] & (1 << 11) else 'background: #fff;'
            self.smc1_alarm_flag_1_12.style = 'background: #ff0;' if ev.smc1_registers[5] & (1 << 12) else 'background: #fff;'
            self.smc1_alarm_flag_1_13.style = 'background: #f00;' if ev.smc1_registers[5] & (1 << 13) else 'background: #fff;'
            self.smc1_alarm_flag_1_14.style = 'background: #f00;' if ev.smc1_registers[5] & (1 << 14) else 'background: #fff;'
            self.smc1_alarm_flag_1_15.style = 'background: #f00;' if ev.smc1_registers[5] & (1 << 15) else 'background: #fff;'

            self.smc1_alarm_flag_2_0.style = 'background: #f00;' if ev.smc1_registers[6] & (1 << 0) else 'background: #fff;'
            self.smc1_alarm_flag_2_1.style = 'background: #ff0;' if ev.smc1_registers[6] & (1 << 1) else 'background: #fff;'
            self.smc1_alarm_flag_2_2.style = 'background: #ff0;' if ev.smc1_registers[6] & (1 << 2) else 'background: #fff;'
            self.smc1_alarm_flag_2_3.style = 'background: #ff0;' if ev.smc1_registers[6] & (1 << 3) else 'background: #fff;'
            self.smc1_alarm_flag_2_4.style = 'background: #f00;' if ev.smc1_registers[6] & (1 << 4) else 'background: #fff;'
            self.smc1_alarm_flag_2_5.style = 'background: #f00;' if ev.smc1_registers[6] & (1 << 5) else 'background: #fff;'
            self.smc1_alarm_flag_2_6.style = 'background: #ff0;' if ev.smc1_registers[6] & (1 << 6) else 'background: #fff;'

            # SMC2

            self.smc2_pv.text = '%f' % (ev.smc2_registers[0] / 10.0).toFixed(1)
            if not self._nevents:
                self.smc2_sv.text = '%f' % (ev.smc2_registers[11] / 10.0)

            self.smc2_fluid_discharging_temp.text = '%f' % (ev.smc2_registers[0] / 10.0).toFixed(1)
            #
            if ev.smc2_registers[4] & (1 << 3):
                self.smc2_fluid_discharging_flow_rate_unit.text = '(GPM)'
            else:
                self.smc2_fluid_discharging_flow_rate_unit.text = '(&#8467;/m)'
            self.smc2_fluid_discharging_flow_rate.text = '%f' % (ev.smc2_registers[1] / 10.0)
            #
            if ev.smc2_registers[4] & (1 << 4):
                self.smc2_fluid_discharging_press_unit.text = '(PSI)'
                self.smc2_fluid_discharging_press.text = '%d' % ev.smc2_registers[2]
            else:
                self.smc2_fluid_discharging_press_unit.text = '(MPa)'
                self.smc2_fluid_discharging_press.text = '%f' % (ev.smc2_registers[2] / 10.0)
            #
            self.smc2_fluid_set_temp.text = '%f' % (ev.smc2_registers[11] / 10.0).toFixed(1)

            self.smc2_status_flag_1_0.style = 'background: #0f0;' if ev.smc2_registers[4] & (1 << 0) else 'background: #fff;'
            self.smc2_status_flag_1_1.style = 'background: #f00;' if ev.smc2_registers[4] & (1 << 1) else 'background: #fff;'
            self.smc2_status_flag_1_2.style = 'background: #ff0;' if ev.smc2_registers[4] & (1 << 2) else 'background: #fff;'
            self.smc2_status_flag_1_5.style = 'background: #0f0;' if ev.smc2_registers[4] & (1 << 5) else 'background: #fff;'

            self.smc2_alarm_flag_1_0.style = 'background: #f00;' if ev.smc2_registers[5] & (1 << 0) else 'background: #fff;'
            self.smc2_alarm_flag_1_1.style = 'background: #f00;' if ev.smc2_registers[5] & (1 << 1) else 'background: #fff;'
            self.smc2_alarm_flag_1_2.style = 'background: #f00;' if ev.smc2_registers[5] & (1 << 2) else 'background: #fff;'
            self.smc2_alarm_flag_1_3.style = 'background: #f00;' if ev.smc2_registers[5] & (1 << 3) else 'background: #fff;'
            self.smc2_alarm_flag_1_4.style = 'background: #f00;' if ev.smc2_registers[5] & (1 << 4) else 'background: #fff;'
            self.smc2_alarm_flag_1_5.style = 'background: #ff0;' if ev.smc2_registers[5] & (1 << 5) else 'background: #fff;'
            self.smc2_alarm_flag_1_6.style = 'background: #ff0;' if ev.smc2_registers[5] & (1 << 6) else 'background: #fff;'
            self.smc2_alarm_flag_1_7.style = 'background: #f00;' if ev.smc2_registers[5] & (1 << 7) else 'background: #fff;'
            self.smc2_alarm_flag_1_8.style = 'background: #f00;' if ev.smc2_registers[5] & (1 << 8) else 'background: #fff;'
            self.smc2_alarm_flag_1_10.style = 'background: #ff0;' if ev.smc2_registers[5] & (1 << 10) else 'background: #fff;'
            self.smc2_alarm_flag_1_11.style = 'background: #f00;' if ev.smc2_registers[5] & (1 << 11) else 'background: #fff;'
            self.smc2_alarm_flag_1_12.style = 'background: #ff0;' if ev.smc2_registers[5] & (1 << 12) else 'background: #fff;'
            self.smc2_alarm_flag_1_13.style = 'background: #f00;' if ev.smc2_registers[5] & (1 << 13) else 'background: #fff;'
            self.smc2_alarm_flag_1_14.style = 'background: #f00;' if ev.smc2_registers[5] & (1 << 14) else 'background: #fff;'
            self.smc2_alarm_flag_1_15.style = 'background: #f00;' if ev.smc2_registers[5] & (1 << 15) else 'background: #fff;'

            self.smc2_alarm_flag_2_0.style = 'background: #f00;' if ev.smc2_registers[6] & (1 << 0) else 'background: #fff;'
            self.smc2_alarm_flag_2_1.style = 'background: #ff0;' if ev.smc2_registers[6] & (1 << 1) else 'background: #fff;'
            self.smc2_alarm_flag_2_2.style = 'background: #ff0;' if ev.smc2_registers[6] & (1 << 2) else 'background: #fff;'
            self.smc2_alarm_flag_2_3.style = 'background: #ff0;' if ev.smc2_registers[6] & (1 << 3) else 'background: #fff;'
            self.smc2_alarm_flag_2_4.style = 'background: #f00;' if ev.smc2_registers[6] & (1 << 4) else 'background: #fff;'
            self.smc2_alarm_flag_2_5.style = 'background: #f00;' if ev.smc2_registers[6] & (1 << 5) else 'background: #fff;'
            self.smc2_alarm_flag_2_6.style = 'background: #ff0;' if ev.smc2_registers[6] & (1 << 6) else 'background: #fff;'

            #
            self._nevents += 1


if __name__ == '__main__':
    app.create_server(host='133.40.145.115', port=44444, new_loop=True)
    app.serve(TemperatureControlSystem)
    # m = app.launch(TemperatureControlSystem)  # for use during development
    app.start()
