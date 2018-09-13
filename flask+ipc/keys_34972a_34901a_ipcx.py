from keys_34972a_34901a_ipc import DAQIPC


class DAQIPCx(DAQIPC):

    def __init__(self, device=None):

        super().__init__(device)
        self._device = device
        self._timestamp = 0

    def copy_data(self, only_new=True):

        data = self.ref_data()
        if self._timestamp != data.timestamp or not only_new:
            self._timestamp = data.timestamp
            return {'device': self._device, 'timestamp': [data.timestamp, 0], 'data': [x for x in data.readings]}
        return None
