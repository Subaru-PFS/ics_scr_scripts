from time import sleep
from smc_hrz_ipc import HRZIPC
from STSpy import Datum, Radio
from telemetry_config import config


class Telemetry(object):

    def __init__(self, device, period):

        self._config = config[device]
        self._period = period
        self._timestamp = 0.0
        self._ipc = HRZIPC(device)
        self._radio = Radio()

        for metric in self._config:
            if 'period' not in metric:
                metric.period = self._period
            metric._prev_timestamp = 0.0
            metric._prev_value = None
        self._min_period = min(metric.period for metric in self._config)

    def run(self):

        while True:
            ipc_data = self._ipc.ref_data()
            if (timestamp := ipc_data.timestamp.to_timestamp()) > self._timestamp:
                self._timestamp = timestamp
                tlm_data = []
                for metric in self._config:
                    if timestamp >= metric._prev_timestamp + metric.period:
                        value = None
                        if metric.type == 'integer':
                            value = ipc_data.registers[metric.address]
                            tlm_data.append(Datum.Integer(id=metric.id, timestamp=int(timestamp), value=value))
                        elif metric.type == 'float':
                            number = ipc_data.registers[metric.address]
                            status = ipc_data.registers[4]
                            if metric.address in (0, 1, 11):
                                # temp. or flow rate
                                number *= 1e-1
                            elif metric.address == 2:
                                if not status & 0x10:
                                    # press. (MPa)
                                    number *= 1e-2
                            value = number
                            tlm_data.append(Datum.Float(id=metric.id, timestamp=int(timestamp), value=value))
                        elif metric.type == 'integer+text':
                            number = ipc_data.registers[metric.address]
                            text = ''
                            if metric.address == 4:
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
                            elif metric.address == 5:
                                # alarm flags 1
                                if number & 0xe99f:
                                    text = 'FAULT'
                                elif number:
                                    text = 'WARNING'
                            elif metric.address == 6:
                                # alarm flags 2
                                if number & 0x0d31:
                                    text = 'FAULT'
                                elif number:
                                    text = 'WARNING'
                            elif metric.address == 12:
                                # run flag
                                if number & 0x1:
                                    text = 'RUN'
                            value = (number, text)
                            tlm_data.append(Datum.IntegerWithText(id=metric.id, timestamp=int(timestamp), value=value))
                        metric._prev_timestamp = timestamp
                        metric._prev_value = value
                if tlm_data:
                    print('tlm_data={}'.format(tlm_data))
                    #self._radio.transmit(tlm_data)
            sleep(self._min_period / 10)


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
