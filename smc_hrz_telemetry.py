from threading import Thread
from time import sleep
from smc_hrz_ipc import HRZIPC
from STSpy import Datum, Radio
from telemetry_config import config


class Telemetry(Thread):

    def __init__(self, device, period):

        super().__init__()

        self._config = config[device]
        self._period = period
        self._timestamp = 0
        self._ipc = HRZIPC(device)
        self._radio = Radio()

    def run(self):

        while True:
            ipc_data = self._ipc.ref_data()
            if ipc_data.timestamp >= self._timestamp + self._period:
                self._timestamp = ipc_data.timestamp
                tlm_data = [
                    Datum.Integer(
                        id=config.id,
                        timestamp=ipc_data.timestamp,
                        value=ipc_data.registers[config.offset]
                    ) for config in self._config
                ]
                # self._radio._transmit(tlm_data)
                sleep(self._period)
            else:
                sleep(1)


if __name__ == '__main__':

    from argparse import ArgumentParser

    parser = ArgumentParser()
    parser.add_argument('--device', metavar='<device>', default='smc1')
    parser.add_argument('--period', metavar='<period>', type=int, default=60)
    args, argv = parser.parse_known_args()

    telemetry = Telemetry(device=args.device, period=args.period)
    telemetry.start()
    telemetry.join()
