from datetime import datetime
from time import sleep
from scr_tcs_ipc import TCSIPC
from STSpy import Datum, Radio
from telemetry_config import config


class Telemetry(object):

    def __init__(self, device, period):

        self._config = config[device]
        self._period = period
        self._timestamp = datetime.now().timestamp() - period
        self._ipc = TCSIPC(device)
        self._radio = Radio()

    def run(self):

        while True:
            ipc_data = self._ipc.ref_data()
            if ipc_data.timestamp.tv_sec >= self._timestamp + self._period:
                self._timestamp = ipc_data.timestamp.tv_sec
                tlm_data = []
                for config in self._config:
                    if config.type == 'integer':
                        tlm_data.append(
                            Datum.Integer(
                                id=config.id,
                                timestamp=ipc_data.timestamp.tv_sec,
                                value=getattr(ipc_data, config.attribute)
                            )
                        )
                    elif config.type == 'float':
                        tlm_data.append(
                            Datum.Float(
                                id=config.id,
                                timestamp=ipc_data.timestamp.tv_sec,
                                value=getattr(ipc_data, config.attribute)
                            )
                        )
                print('tlm_data={}'.format(tlm_data))
                # self._radio.transmit(tlm_data)
                sleep(self._period)
            else:
                sleep(1)


if __name__ == '__main__':

    from argparse import ArgumentParser

    parser = ArgumentParser()
    parser.add_argument('--device', metavar='<device>', default='tcs')
    parser.add_argument('--period', metavar='<period>', type=int, default=300)
    parser.add_argument('--retry-wait', metavar='<retry_wait>', type=int, default=30)
    args, _ = parser.parse_known_args()

    while True:
        try:
            telemetry = Telemetry(device=args.device, period=args.period)
            telemetry.run()
        except OSError as e:
            print(e)
        sleep(args.retry_wait)
