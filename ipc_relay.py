from flexx import app, event

import argparse
import atexit
import queue

import keysight_34972a_34901a_ipc
import smc_hrz_ipc
import eaton_epdu_ipc
import smc_ccs_ipc


class Relay(event.HasEvents):

    def __init__(self):

        super().__init__()

        parser = argparse.ArgumentParser()
        parser.add_argument('--keysight1-device', metavar='<keysight1_device>', default='keysight1')
        parser.add_argument('--keysight2-device', metavar='<keysight2_device>', default='keysight2')
        parser.add_argument('--smc1-device', metavar='<smc1_device>', default='smc1')
        parser.add_argument('--smc2-device', metavar='<smc2_device>', default='smc2')
        parser.add_argument('--eaton1-device', metavar='<eaton1_device>', default='eaton1')
        parser.add_argument('--eaton2-device', metavar='<eaton2_device>', default='eaton2')
        parser.add_argument('--ccs-device', metavar='<ccs_device>', default='ccs')
        args = parser.parse_args()

        self.keysight1_proxy = keysight_34972a_34901a_ipc.DAQIPC(args.keysight1_device)
        self.keysight2_proxy = keysight_34972a_34901a_ipc.DAQIPC(args.keysight2_device)
        self.smc1_proxy = smc_hrz_ipc.HRZIPC(args.smc1_device)
        self.smc2_proxy = smc_hrz_ipc.HRZIPC(args.smc2_device)
        self.eaton1_proxy = eaton_epdu_ipc.EPDUIPC(args.eaton1_device)
        self.eaton2_proxy = eaton_epdu_ipc.EPDUIPC(args.eaton2_device)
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

    def _process_command(self):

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
            elif command[0] == 'eaton1_state_change':
                print('eaton1: set_state(%d,%d)' % (command[1], command[2]))
                command = eaton_epdu_ipc.EPDUCommand(eaton_epdu_ipc.EPDUCommandId.SET_STATE, command[1], command[2])
                self.eaton1_proxy.enqueue_command(command, 0)
            elif command[0] == 'eaton2_state_change':
                print('eaton2: set_state(%d,%d)' % (command[1], command[2]))
                command = eaton_epdu_ipc.EPDUCommand(eaton_epdu_ipc.EPDUCommandId.SET_STATE, command[1], command[2])
                self.eaton2_proxy.enqueue_command(command, 0)

    @event.emitter
    def keysight_info(self):

        return dict(
            keysight1_data=self.keysight1_proxy.copy_data().readings,
            keysight2_data=self.keysight2_proxy.copy_data().readings,
        )
        
    @event.emitter
    def smc1_info(self):

        return dict(
            registers=self.smc1_proxy.copy_data().registers,
        )

    @event.emitter
    def smc2_info(self):

        return dict(
            registers=self.smc2_proxy.copy_data().registers,
        )

    @event.emitter
    def eaton_info(self):

        return dict(
            eaton1_states=self.eaton1_proxy.copy_data().states,
            eaton2_states=self.eaton2_proxy.copy_data().states,
        )
        
    @event.emitter
    def ccs_info(self):

        return dict(
            timestamp=self.ccs_proxy.copy_data().timestamp,
            process_value=self.ccs_proxy.copy_data().process_value,
            setpoint_value=self.ccs_proxy.copy_data().setpoint_value,
            offset_value=self.ccs_proxy.copy_data().offset_value,
            control_value=self.ccs_proxy.copy_data().control_value,
            proportional_gain=self.ccs_proxy.copy_data().proportional_gain,
            integral_gain=self.ccs_proxy.copy_data().integral_gain,
            derivative_gain=self.ccs_proxy.copy_data().derivative_gain,
            integral_limit=self.ccs_proxy.copy_data().integral_limit,
            back_calculation_gain=self.ccs_proxy.copy_data().back_calculation_gain,
            control_limit=self.ccs_proxy.copy_data().control_limit,
            control_hysteresis=self.ccs_proxy.copy_data().control_hysteresis,
            sampling_interval=self.ccs_proxy.copy_data().sampling_interval,
            system_state=self.ccs_proxy.copy_data().system_state,
        )

    @event.emitter
    def system_info(self):

        return dict(
            sessions=self._n_connections,
            total_sessions=app.manager.total_sessions,
            keysight1_data=self.keysight1_proxy.copy_data().readings,
            keysight2_data=self.keysight2_proxy.copy_data().readings,
            smc1_registers=self.smc1_proxy.copy_data().registers,
            smc2_registers=self.smc2_proxy.copy_data().registers,
            eaton1_states=self.eaton1_proxy.copy_data().states,
            eaton2_states=self.eaton2_proxy.copy_data().states,
            ccs_timestamp=self.ccs_proxy.copy_data().timestamp,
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
            self._process_command()
        except Exception as e:
            print('Relay.refresh: _process_command: %s' % e)

        try:
            self.keysight_info()
        except Exception as e:
            print('Relay.refresh: keysight_info: %s' % e)

        try:
            self.smc1_info()
        except Exception as e:
            print('Relay.refresh: smc1_info: %s' % e)

        try:
            self.smc2_info()
        except Exception as e:
            print('Relay.refresh: smc2_info: %s' % e)

        try:
            self.eaton_info()
        except Exception as e:
            print('Relay.refresh: eaton_info: %s' % e)

        try:
            self.ccs_info()
        except Exception as e:
            print('Relay.refresh: ccs_info: %s' % e)

        try:
            self.system_info()
        except Exception as e:
            print('Relay.refresh: system_info: %s' % e)

        app.call_later(1, self.refresh)


# Create global relay
relay = Relay()
