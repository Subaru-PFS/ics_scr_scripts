from scr_tcs1_ipc import TCS1IPC, TCS1Command, TCS1CommandId


class TCS1IPCx(TCS1IPC):

    def __init__(self, device=None):

        super().__init__(device)
        self._device = device
        self._timestamp = 0

    def copy_data(self, only_new=True):

        data = self.ref_data()
        if self._timestamp != data.timestamp or not only_new:
            self._timestamp = data.timestamp
            return {
                'device': self._device,
                'timestamp': [data.timestamp, 0],
                'process_value': data.process_value,
                'setpoint_value': data.setpoint_value,
                'offset_value': data.offset_value,
                'control_value': data.control_value,
                'proportional_gain': data.proportional_gain,
                'integral_gain': data.integral_gain,
                'derivative_gain': data.derivative_gain,
                'integral_limit': data.integral_limit,
                'back_calculation_gain': data.back_calculation_gain,
                'control_limit': data.control_limit,
                'control_hysteresis': data.control_hysteresis,
                'sampling_interval': data.sampling_interval,
                'system_state': data.system_state,
                'process_value_weights': [x for x in data.process_value_weights]
            }
        return None
