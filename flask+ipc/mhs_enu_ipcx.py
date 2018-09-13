from mhs_enu_ipc import ENUIPC


class ENUIPCx(ENUIPC):

    def __init__(self, device=None):

        super().__init__(device)
        self._device = device
        self._timestamp = (0, 0)

    def copy_data(self, only_new=True):

        data = self.ref_data()
        if self._timestamp != (data.timestamp.tv_sec, data.timestamp.tv_nsec) or not only_new:
            self._timestamp = (data.timestamp.tv_sec, data.timestamp.tv_nsec)
            return {'device': self._device, 'timestamp': [data.timestamp.tv_sec, data.timestamp.tv_nsec], 'data': [x for x in data.temps]}
        return None
