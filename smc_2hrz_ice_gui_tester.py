from time import time
from flexx import app, ui, event

# Modifed version of flexx.ui.PlotWidget
from plotwidget import PlotWidget

import argparse
import atexit
import queue
import sys

import Ice
import SMC
import KEYS

nsamples = 100


class Relay(event.HasEvents):

    def __init__(self):

        super().__init__()

        parser = argparse.ArgumentParser()
        parser.add_argument('--host', metavar='<host>', default='localhost')
        parser.add_argument('--keys1-port', metavar='<keys1_port>', type=int, default=55511)
        # parser.add_argument('--keys2-port', metavar='<keys2_port>', type=int, default=55512)
        parser.add_argument('--smc1-port', metavar='<smc1_port>', type=int, default=55514)
        parser.add_argument('--smc2-port', metavar='<smc2_port>', type=int, default=55515)
        args, _ = parser.parse_known_args()

        self.communicator = Ice.initialize(sys.argv)
        atexit.register(self._exit_handler)
        self.keys1_proxy = KEYS.SCPIIcePrx.uncheckedCast(
            self.communicator.stringToProxy(
                'SCPI:default -h %s -p %s' % (args.host, args.keys1_port)
            )
        )
        # self.keys2 = KEYS.SCPIIcePrx.uncheckedCast(
        #     self.communicator.stringToProxy(
        #         'SCPI:default -h %s -p %s' % (args.host, args.keys2_port)
        #     )
        # )
        self.smc1_proxy = SMC.HRZThermoChillerIcePrx.uncheckedCast(
            self.communicator.stringToProxy(
                'HRZThermoChiller:default -h %s -p %s' % (args.host, args.smc1_port)
            )
        )
        self.smc2_proxy = SMC.HRZThermoChillerIcePrx.uncheckedCast(
            self.communicator.stringToProxy(
                'HRZThermoChiller:default -h %s -p %s' % (args.host, args.smc2_port)
            )
        )
        self.commands = queue.Queue()

        app.manager.connect(self._set_n_connections, 'connections_changed')
        self._set_n_connections()
        self.refresh()

    def _exit_handler(self):

        self.communicator.destroy()

    def _set_n_connections(self, *events):

        n = 0
        for name in app.manager.get_app_names():
            proxies = app.manager.get_connections(name)
            n += len(proxies)
        self._n_connections = n
        #self.system_status()

    @event.emitter
    def system_status(self):

        while not self.commands.empty():
            command = self.commands.get()
            print('command %s received' % str(command))
            if command[0] == 'smc1_run':
                print('smc1: run_start')
                self.smc1_proxy.run_start()
            elif command[0] == 'smc1_stop':
                print('smc1: run_stop')
                self.smc1_proxy.run_stop()
            elif command[0] == 'smc1_set_temperature':
                print('smc1: set_temperature(%d)' % round(command[1] * 10))
                self.smc1_proxy.set_temperature_setter(round(command[1] * 10))
            elif command[0] == 'smc2_run':
                print('smc2: run_start')
                self.smc2_proxy.run_start()
            elif command[0] == 'smc2_stop':
                print('smc2: run_stop')
                self.smc2_proxy.run_stop()
            elif command[0] == 'smc2_set_temperature':
                print('smc2: set_temperature(%d)' % round(command[1] * 10))
                self.smc2_proxy.set_temperature_setter(round(command[1] * 10))

        return dict(
            sessions=self._n_connections,
            total_sessions=app.manager.total_sessions,
            smc1_registers=self.smc1_proxy.read_registers(0x0000, 16),
            smc2_registers=self.smc2_proxy.read_registers(0x0000, 16),
            keys1_data=self.keys1_proxy.read(),
            # keys2_data=self.keys2_proxy.read(),
        )

    def refresh(self):

        try:
            self.system_status()
        except Ice.Exception as e:
            print('Relay.refresh: system_status: %s' % e)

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
                                    ui.Button(text='Run', flex=(0, 1))
                                with ui.VBox():
                                    ui.Button(text='Stop', flex=(0, 1))
                                with ui.VBox():
                                    with ui.HBox():
                                        with ui.VBox():
                                            ui.Label(text='SV (&#8451;)')
                                            ui.LineEdit(text='')
                                        with ui.VBox():
                                            ui.Label(text='PV (&#8451;)')
                                            self.pid_pv = ui.LineEdit(text='', disabled=True)
                                    with ui.HBox():
                                        with ui.VBox():
                                            ui.Label(text='SV Offset (&#8451;)')
                                            ui.LineEdit(text='-0.6')
                                        with ui.VBox():
                                            ui.Label(text='CV (&#8451;)')
                                            self.pid_cv = ui.LineEdit(text='', disabled=True)
                                    with ui.HBox():
                                        with ui.VBox():
                                            ui.Label(text='Proportional Gain')
                                            ui.LineEdit(text='1.0')
                                        with ui.VBox():
                                            ui.Label(text='Integral Gain')
                                            ui.LineEdit(text='0.005')
                                    with ui.HBox():
                                        with ui.VBox():
                                            ui.Label(text='Back Calculation Gain')
                                            ui.LineEdit(text='1.0')
                                        with ui.VBox():
                                            ui.Label(text='Integral Limit (&#8451;)')
                                            ui.LineEdit(text='1.0')
                                    with ui.HBox():
                                        with ui.VBox():
                                            ui.Label(text='Control Limt (&#8451;)')
                                            ui.LineEdit(text='1.0')
                                        with ui.VBox():
                                            ui.Label(text='Hysteresis (&#8451;)')
                                            ui.LineEdit(text='0.02')
                                    with ui.VBox():
                                        ui.Label(text='Sampling Interval (s)')
                                        ui.LineEdit(text='600.0')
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

    @relay.connect('system_status')  # note that we connect to relay
    def _push_status(self, *events):

        if not self.session.status:
            return relay.disconnect('system_status:' + self.id)
        self.emit('system_status', events[-1])

    def _do_work(self, *events):

        etime = time() + len(events)
        while time() < etime:
            pass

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
                relay.commands.put(('smc1_set_temperature', value))
        except ValueError:
            self.smc1_sv.style = 'background: #f00;'

    def _smc2_sv_submitted(self, *events):

        try:
            value = float(self.smc2_sv.text)
            if value < -5 or 25 < value:
                self.smc2_sv.style = 'background: #f00;'
            else:
                self.smc2_sv.style = 'background: #fff;'
                relay.commands.put(('smc2_set_temperature', value))
        except ValueError:
            self.smc2_sv.style = 'background: #f00;'

    class JS:

        nsamples = nsamples

        def init(self):

            super().init()
            self.start_time = time()

            self._nevents = 0
            
        @event.connect('!system_status')
        def _update_status(self, *events):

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
            temps.append(ev.keys1_data[0])
            temps = temps[-self.nsamples:]
            self.pid_pv_plot.ydata = temps

            self.pid_cv_plot.xdata = times
            temps = self.pid_cv_plot.ydata
            temps.append(ev.smc1_registers[11] / 10.0)
            temps = temps[-self.nsamples:]
            self.pid_cv_plot.ydata = temps

            # PID

            self.pid_pv.text = '%f' % (ev.keys1_data[0]).toFixed(2)
            self.pid_cv.text = '%f' % (ev.smc1_registers[11] / 10.0).toFixed(2)
            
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

    parser = argparse.ArgumentParser()
    parser.add_argument('--server-address', metavar='<server_address>', default='localhost')
    parser.add_argument('--server-port', metavar='<server_port>', type=int, default=44444)
    args, _ = parser.parse_known_args()
    app.create_server(host=args.server_address, port=args.server_port, new_loop=True)
    app.serve(TemperatureControlSystem)
    # m = app.launch(TemperatureControlSystem)  # for use during development
    app.start()
