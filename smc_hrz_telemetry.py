from datetime import datetime
from time import sleep
from smc_hrz_ipc import HRZIPC
from STSpy import Datum, Radio
from telemetry_config import config


class Telemetry(object):

    def __init__(self, device, period):

        self._config = config[device]
        self._period = period
        self._timestamp = datetime.now().timestamp() - period
        self._ipc = HRZIPC(device)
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
                                value=ipc_data.registers[config.address]
                            )
                        )
                    elif config.type == 'float':
                        number = ipc_data.registers[config.address]
                        status = ipc_data.registers[4]
                        if config.address in (0, 1, 11):
                            # temp. or flow rate
                            number *= 1e-1
                        elif config.address == 2:
                            if not status & 0x10:
                                # press. (MPa)
                                number *= 1e-2
                        tlm_data.append(
                            Datum.Float(
                                id=config.id,
                                timestamp=ipc_data.timestamp.tv_sec,
                                value=number
                            )
                        )
                    elif config.type == 'integer+text':
                        number = ipc_data.registers[config.address]
                        text = ''
                        if config.address == 4:
                            # status flags
                            if number & 0x2:
                                text = 'FAULT'
                            elif number & 0x4:
                                text = 'WARNING'
                            elif number & 0x100:
                                text = 'TIMEOUT'
                            elif number & 0x1:
                                text = 'RUN'
                            elif number & 0x20:
                                text = 'REMOTE'
                        elif config.address == 5:
                            # alarm flags 1
                            if number & 0xe99f:
                                text = 'FAULT'
                            elif number:
                                text = 'WARNING'
                        elif config.address == 6:
                            # alarm flags 2
                            if number & 0x0d31:
                                text = 'FAULT'
                            elif number:
                                text = 'WARNING'
                        elif config.address == 12:
                            # run flag
                            if number & 0x1:
                                text = 'RUN'
                        tlm_data.append(
                            Datum.IntegerWithText(
                                id=config.id,
                                timestamp=ipc_data.timestamp.tv_sec,
                                value=(number, text)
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
    parser.add_argument('--device', metavar='<device>', default='smc1')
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
