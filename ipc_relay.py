from flexx import app, event

import argparse
import atexit
import queue

import keys_34972a_34901a_ipc
import smc_hrz_ipc
import etn_pdu_ipc
import scr_tcs_ipc


class Relay(event.HasEvents):

    def __init__(self):

        super().__init__()

        parser = argparse.ArgumentParser()
        parser.add_argument('--keys1-device', metavar='<keys1_device>', default='keys1')
        parser.add_argument('--keys2-device', metavar='<keys2_device>', default='keys2')
        parser.add_argument('--keys3-device', metavar='<keys3_device>', default='keys3')
        parser.add_argument('--smc1-device', metavar='<smc1_device>', default='smc1')
        parser.add_argument('--smc2-device', metavar='<smc2_device>', default='smc2')
        parser.add_argument('--etn1-device', metavar='<etn1_device>', default='etn1')
        parser.add_argument('--etn2-device', metavar='<etn2_device>', default='etn2')
        parser.add_argument('--etn3-device', metavar='<etn3_device>', default='etn3')
        parser.add_argument('--tcs-device', metavar='<tcs_device>', default='tcs')
        args, _ = parser.parse_known_args()

        self.keys1_proxy = keys_34972a_34901a_ipc.DAQIPC(args.keys1_device)
        self.keys2_proxy = keys_34972a_34901a_ipc.DAQIPC(args.keys2_device)
        self.keys3_proxy = keys_34972a_34901a_ipc.DAQIPC(args.keys3_device)
        self.smc1_proxy = smc_hrz_ipc.HRZIPC(args.smc1_device)
        self.smc2_proxy = smc_hrz_ipc.HRZIPC(args.smc2_device)
        self.etn1_proxy = etn_pdu_ipc.PDUIPC(args.etn1_device)
        self.etn2_proxy = etn_pdu_ipc.PDUIPC(args.etn2_device)
        self.etn3_proxy = etn_pdu_ipc.PDUIPC(args.etn3_device)
        self.tcs_proxy = scr_tcs_ipc.TCSIPC(args.tcs_device)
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
        self.system_info()

    def _process_command(self):

        while not self.commands.empty():
            command = self.commands.get()
            print('command %s received' % str(command))
            if command[0] == 'pid_run':
                print('tcs: run_start')
                command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.RUN_START, 0, 0.0)
                self.tcs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_stop':
                print('tcs: run_stop')
                command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.RUN_STOP, 0, 0.0)
                self.tcs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_setpoint_value_change':
                print('tcs: setpoint_value(%f)' % command[1])
                command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.SETPOINT_VALUE, 0, command[1])
                self.tcs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_offset_value_change':
                print('tcs: offset_value(%f)' % command[1])
                command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.OFFSET_VALUE, 0, command[1])
                self.tcs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_proportional_gain_change':
                print('tcs: proportional_gain(%f)' % command[1])
                command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.PROPORTIONAL_GAIN, 0, command[1])
                self.tcs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_integral_gain_change':
                print('tcs: integral_gain(%f)' % command[1])
                command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.INTEGRAL_GAIN, 0, command[1])
                self.tcs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_derivative_gain_change':
                print('tcs: derivative_gain(%f)' % command[1])
                command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.DERIVATIVE_GAIN, 0, command[1])
                self.tcs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_integral_limit_change':
                print('tcs: integral_limit(%f)' % command[1])
                command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.INTEGRAL_LIMIT, 0, command[1])
                self.tcs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_back_calculation_gain_change':
                print('tcs: back_calculation_gain(%f)' % command[1])
                command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.BACK_CALCULATION_GAIN, 0, command[1])
                self.tcs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_control_limit_change':
                print('tcs: control_limit(%f)' % command[1])
                command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.CONTROL_LIMIT, 0, command[1])
                self.tcs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_control_hysteresis_change':
                print('tcs: control_hysteresis(%f)' % command[1])
                command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.CONTROL_HYSTERESIS, 0, command[1])
                self.tcs_proxy.enqueue_command(command, 0)
            elif command[0] == 'pid_sampling_interval_change':
                print('tcs: sampling_interval(%d)' % command[1])
                command = scr_tcs_ipc.TCSCommand(scr_tcs_ipc.TCSCommandId.SAMPLING_INTERVAL, command[1], 0.0)
                self.tcs_proxy.enqueue_command(command, 0)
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
            elif command[0] == 'etn1_state_change':
                print('etn1: set_state(%d,%d)' % (command[1], command[2]))
                command = etn_pdu_ipc.PDUCommand(etn_pdu_ipc.PDUCommandId.SET_STATE, command[1], command[2])
                self.etn1_proxy.enqueue_command(command, 0)
            elif command[0] == 'etn2_state_change':
                print('etn2: set_state(%d,%d)' % (command[1], command[2]))
                command = etn_pdu_ipc.PDUCommand(etn_pdu_ipc.PDUCommandId.SET_STATE, command[1], command[2])
                self.etn2_proxy.enqueue_command(command, 0)
            elif command[0] == 'etn3_state_change':
                print('etn3: set_state(%d,%d)' % (command[1], command[2]))
                command = etn_pdu_ipc.PDUCommand(etn_pdu_ipc.PDUCommandId.SET_STATE, command[1], command[2])
                self.etn3_proxy.enqueue_command(command, 0)

    @event.emitter
    def keys1_info(self):

        return dict(
            keys1=self.keys1_proxy.copy_data().readings,
        )

    @event.emitter
    def keys2_info(self):

        return dict(
            keys2=self.keys2_proxy.copy_data().readings,
        )

    @event.emitter
    def keys3_info(self):

        return dict(
            keys3=self.keys3_proxy.copy_data().readings,
        )

    @event.emitter
    def keys_info(self):

        return dict(
            keys1=self.keys1_proxy.copy_data().readings,
            keys2=self.keys2_proxy.copy_data().readings,
            keys3=self.keys3_proxy.copy_data().readings,
        )
        
    @event.emitter
    def smc1_info(self):

        return dict(
            smc1=self.smc1_proxy.copy_data().registers,
        )

    @event.emitter
    def smc2_info(self):

        return dict(
            smc2=self.smc2_proxy.copy_data().registers,
        )

    @event.emitter
    def etn1_status(self):

        data = self.etn1_proxy.copy_data()
        return dict(
            timestamp=data.timestamp,
            data=data.states,
        )

    @event.emitter
    def etn2_status(self):

        data = self.etn2_proxy.copy_data()
        return dict(
            timestamp=data.timestamp,
            data=data.states,
        )

    @event.emitter
    def etn3_status(self):

        data = self.etn3_proxy.copy_data()
        return dict(
            timestamp=data.timestamp,
            data=data.states,
        )

    @event.emitter
    def tcs_info(self):

        return dict(
            timestamp=self.tcs_proxy.copy_data().timestamp,
            process_value=self.tcs_proxy.copy_data().process_value,
            setpoint_value=self.tcs_proxy.copy_data().setpoint_value,
            offset_value=self.tcs_proxy.copy_data().offset_value,
            control_value=self.tcs_proxy.copy_data().control_value,
            proportional_gain=self.tcs_proxy.copy_data().proportional_gain,
            integral_gain=self.tcs_proxy.copy_data().integral_gain,
            derivative_gain=self.tcs_proxy.copy_data().derivative_gain,
            integral_limit=self.tcs_proxy.copy_data().integral_limit,
            back_calculation_gain=self.tcs_proxy.copy_data().back_calculation_gain,
            control_limit=self.tcs_proxy.copy_data().control_limit,
            control_hysteresis=self.tcs_proxy.copy_data().control_hysteresis,
            sampling_interval=self.tcs_proxy.copy_data().sampling_interval,
            system_state=self.tcs_proxy.copy_data().system_state,
        )

    @event.emitter
    def system_info(self):

        return dict(
            sessions=self._n_connections,
            total_sessions=app.manager.total_sessions,
        )

    def refresh(self):

        try:
            self._process_command()
        except Exception as e:
            print('Relay.refresh: _process_command: %s' % e)

        try:
            self.keys1_info()
        except Exception as e:
            print('Relay.refresh: keys1_info: %s' % e)

        try:
            self.keys2_info()
        except Exception as e:
            print('Relay.refresh: keys2_info: %s' % e)

        try:
            self.keys3_info()
        except Exception as e:
            print('Relay.refresh: keys3_info: %s' % e)

        try:
            self.keys_info()
        except Exception as e:
            print('Relay.refresh: keys_info: %s' % e)

        try:
            self.smc1_info()
        except Exception as e:
            print('Relay.refresh: smc1_info: %s' % e)

        try:
            self.smc2_info()
        except Exception as e:
            print('Relay.refresh: smc2_info: %s' % e)

        try:
            self.etn1_status()
        except Exception as e:
            print('Relay.refresh: etn1_status: %s' % e)

        try:
            self.etn2_status()
        except Exception as e:
            print('Relay.refresh: etn2_status: %s' % e)

        try:
            self.etn3_status()
        except Exception as e:
            print('Relay.refresh: etn3_status: %s' % e)

        try:
            self.tcs_info()
        except Exception as e:
            print('Relay.refresh: tcs_info: %s' % e)

        try:
            self.system_info()
        except Exception as e:
            print('Relay.refresh: system_info: %s' % e)

        app.call_later(1, self.refresh)


# Create global relay
relay = Relay()
