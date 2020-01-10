from datetime import datetime
from glob import glob
from flask import url_for
from bokeh.embed import components
from bokeh.models.tools import HoverTool
from bokeh.plotting import figure
from datetime_range import datetime_range
from device_config import DEVICES


def render_graph(logdir=None, metrics=None, start=None, end=None, options={}):

    def color_palette():

        from itertools import cycle
        from bokeh.palettes import Category20
        yield from cycle(Category20[20])

    hover = HoverTool(
        tooltips=[
            ('index', '$index'),
            ('data (x, y)', '(@x{%F %T.%3N}, $y)'),
            ('screen (x, y)', '($sx, $sy)')
        ],
        formatters={'x': 'datetime'}
    )
    tools = ('pan, box_zoom, wheel_zoom, save, reset', hover)
    p = figure(tools=tools, x_axis_type='datetime', **options)
    color = color_palette()
    ts_start = start.timestamp()
    ts_end = end.timestamp()
    devices = {}
    for metric in metrics:
        devices.setdefault(metric[0], []).append(metric[1])
    for device in devices:
        timestamp = []
        data = {channel: [] for channel in devices[device]}
        for date in datetime_range(datetime(year=start.year, month=start.month, day=start.day), end):
            pattern = '{}/{}-{}T*.log'.format(logdir, device, date.strftime('%Y-%m-%d'))
            filepaths = sorted(glob(pattern))
            for filepath in filepaths:
                with open(filepath, 'r') as file:
                    for line in file:
                        if '[I] {}: data ='.format(device) in line:
                            offset = line.find('data = ') + 7
                            columns = line[offset:].strip().split(' ')
                            ts = int(columns[0]) + 1e-9 * int(columns[1])
                            if ts_start <= ts and ts < ts_end:
                                timestamp.append(datetime.fromtimestamp(ts))
                                if device in ('smc1', 'smc2'):
                                    for channel in devices[device]:
                                        if channel in (1, 2, 12):
                                            data[channel].append(1e-1 * float(columns[channel + 1]))
                                        elif channel in (3,):
                                            data[channel].append(1e-2 * float(columns[channel + 1]))
                                else:
                                    for channel in devices[device]:
                                        data[channel].append(float(columns[channel + 1]))
        for channel in devices[device]:
            p.line(x=timestamp, y=data[channel], color=next(color), line_width=2, legend=DEVICES[device][channel])
    if p.legend:
        p.legend.background_fill_alpha = 0.5
        p.legend.click_policy = 'hide'
        # p.legend.label_text_font_size = '10pt'
        p.legend.label_height = 10 # 20
        p.legend.glyph_height = 10 # 20
        p.legend.spacing = 0 # 3
    script, div = components(p)
    head = '''
<link rel="stylesheet" href="{}">
<script src="{}"></script>
<script>Bokeh.set_log_level("info");</script>
'''.format(
        url_for('static', filename='css/bokeh.min.css'),
        url_for('static', filename='js/bokeh.min.js')
    )
    return head, script, div
