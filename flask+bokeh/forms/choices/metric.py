from device_config import DEVICES


def metric_choices():

    return [('{},{}'.format(x, y), DEVICES[x][y]) for x in DEVICES for y in DEVICES[x]]


def coerce_metric(metric):

    # 'keys3,1' -> ('keys3', 1)
    elements = metric.split(',')
    return (elements[0], int(elements[1]))
