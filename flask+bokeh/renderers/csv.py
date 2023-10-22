from datetime import datetime
from glob import glob
from datetime_range import datetime_range
from device_config import DEVICES


def render_csv(logdir=None, metrics=None, start=None, end=None):

    head, script, div = '', '', ''
    ts_start = start.timestamp()
    ts_end = end.timestamp()
    devices = {}
    for metric in metrics:
        devices.setdefault(metric[0], []).append(metric[1])
    div += '<pre id="data">\n'
    for device in devices:
        div += '"Datetime"' + ','.join([''] + ['"{}"'.format(DEVICES[device][channel]) for channel in devices[device]]) + '\r\n'
        for date in datetime_range(datetime(year=start.year, month=start.month, day=start.day), end):
            pattern = '{}/{}-{}T*.log'.format(logdir, device, date.strftime('%Y-%m-%d'))
            filepaths = sorted(glob(pattern))
            for filepath in filepaths:
                with open(filepath, 'r') as file:
                    for line in file:
                        if any(x in line for x in ('[I] data =', '[I] {}: data ='.format(device))):
                            offset = line.find('data = ') + 7
                            columns = line[offset:].strip().split(' ')
                            ts = int(columns[0]) + 1e-9 * int(columns[1])
                            if ts_start <= ts and ts < ts_end:
                                if device in ('smc1', 'smc2'):
                                    for channel in devices[device]:
                                        if channel in (1, 2, 12):
                                            columns[channel + 1] = '{:.1f}'.format(1e-1 * int(columns[channel + 1]))
                                        elif channel in (3,):
                                            columns[channel + 1] = '{:.2f}'.format(1e-2 * int(columns[channel + 1]))
                                div += '"{}"'.format(datetime.fromtimestamp(ts)) + ','.join([''] + ['{}'.format(column) for column in [columns[channel + 1] for channel in devices[device]]]) + '\r\n'
    div += '</pre>\n'
    return head, script, div
