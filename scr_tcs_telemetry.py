from time import sleep
from scr_tcs_ipc import TCSIPC
from STSpy import Datum, Radio
from telemetry_config import config


class Telemetry(object):

    def __init__(self, device, period):

        self._config = config[device]
        self._period = period
        self._timestamp = 0.0
        self._ipc = TCSIPC(device)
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
                            value = getattr(ipc_data, metric.attribute)
                            tlm_data.append(Datum.Integer(id=metric.id, timestamp=int(timestamp), value=value))
                        elif metric.type == 'float':
                            value = getattr(ipc_data, metric.attribute)
                            tlm_data.append(Datum.Float(id=metric.id, timestamp=int(timestamp), value=value))
                        metric._prev_timestamp = timestamp
                        metric._prev_value = value
                if tlm_data:
                    print('tlm_data={}'.format(tlm_data))
                    #self._radio.transmit(tlm_data)
            sleep(self._min_period / 10)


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
