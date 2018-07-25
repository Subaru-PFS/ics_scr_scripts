from time import localtime, strftime
from flexx.pyscript import window
from flexx import event
from flexx.ui.widgets._canvas import CanvasWidget


class PlotWidget2(CanvasWidget):

    CSS = '.flx-PlotWidget {min-width: 300px; min-height: 200px;}'

    class Both:

        @event.prop
        def xdata(self, v=()):
            return [float(f) for f in v]

        @event.prop
        def ydata(self, v=()):
            return [float(f) for f in v]

        @event.prop
        def yrange(self, v=None):
            if v is not None:
                v = tuple([float(f) for f in v])
                assert len(v) == 2
            return v

        @event.prop
        def line_color(self, v='blue'):
            return str(v)

        # todo: allow setting alpha as #rrggbbaa and #rgba
        @event.prop
        def marker_color(self, v='blue'):
            return str(v)

        @event.prop
        def line_width(self, v=2):
            return float(v)

        @event.prop
        def marker_size(self, v=6):
            return float(v)

        @event.prop
        def xlabel(self, v=''):
            return str(v)

        @event.prop
        def ylabel(self, v=''):
            return str(v)

        @event.prop
        def y2data(self, v=()):
            return [float(f) for f in v]

        @event.prop
        def line2_color(self, v='red'):
            return str(v)

        # todo: allow setting alpha as #rrggbbaa and #rgba
        @event.prop
        def marker2_color(self, v='red'):
            return str(v)

        @event.prop
        def y2label(self, v=''):
            return str(v)

    class JS:

        def init(self):
            super().init()
            self._context = self.node.getContext('2d')

            # create tick units
            self._tick_units = []
            for e in range(-10, 10):
                for i in [10, 20, 25, 50]:
                    self._tick_units.append(i * 10**e)

        @event.connect(
            'xdata', 'ydata', 'yrange', 'line_color', 'line_width', 'marker_color', 'marker_size', 'xlabel', 'ylabel', 'title',
            'size', 'y2data', 'line2_color', 'marker2_color', 'y2label'
        )
        def update(self, *events):
            window.requestAnimationFrame(self._update)

        def _update(self):
            xdata, ydata, y2data = self.xdata, self.ydata, self.y2data
            yrange = self.yrange
            lc, l2c, lw = self.line_color, self.line2_color, self.line_width
            mc, m2c, ms = self.marker_color, self.marker2_color, self.marker_size
            title, xlabel, ylabel, y2label = self.title, self.xlabel, self.ylabel, self.y2label

            # Prepare
            ctx = self._context
            w, h = self.node.clientWidth, self.node.clientHeight

            # Get range
            xmin, xmax = 0, 1
            ymin, ymax = 0, 1
            #
            if xdata:
                xmin, xmax = min(xdata), max(xdata)
                if xmax - xmin > 0.0:
                    xmin -= (xmax - xmin) * 0.02
                    xmax += (xmax - xmin) * 0.02
                else:
                    xmin -= 0.5
                    xmax += 0.5
            #
            if yrange:
                ymin, ymax = yrange
            elif ydata:
                if y2data:
                    ymin, ymax = min(min(ydata), min(y2data)), max(max(ydata), max(y2data))
                else:
                    ymin, ymax = min(ydata), max(ydata)
                if ymax - ymin > 0.0:
                    ymin -= (ymax - ymin) * 0.02
                    ymax += (ymax - ymin) * 0.02
                else:
                    ymin -= 0.5
                    ymax += 0.5

            # Convert to screen coordinates
            # 0.5 offset so we land on whole pixels with axis
            lpad = rpad = bpad = tpad = 25.5
            lpad += 30
            if title:
                tpad += 10
            if xlabel:
                bpad += 20
            if ylabel or y2label:
                lpad += 20
            scale_x = (w - lpad - rpad) / (xmax - xmin)
            scale_y = (h - bpad - tpad) / (ymax - ymin)
            sxdata = [lpad + (x - xmin) * scale_x for x in xdata]
            sydata = [bpad + (y - ymin) * scale_y for y in ydata]
            sy2data = [bpad + (y2 - ymin) * scale_y for y2 in y2data]

            # Define ticks
            x_ticks = self._get_ticks(scale_x, xmin, xmax)
            y_ticks = self._get_ticks(scale_y, ymin, ymax, 3)
            sx_ticks = [lpad + (x - xmin) * scale_x for x in x_ticks]
            sy_ticks = [bpad + (y - ymin) * scale_y for y in y_ticks]

            ctx.clearRect(0, 0, w, h)

            # Draw inner background
            ctx.fillStyle = 'white'
            ctx.fillRect(lpad, tpad, w - lpad - rpad, h - bpad - tpad)

            # Draw ticks
            ctx.beginPath()
            ctx.lineWidth = 1
            ctx.strokeStyle = '#444'
            for sx in sx_ticks:
                ctx.moveTo(sx, h - bpad)
                ctx.lineTo(sx, h - bpad + 5)
            for sy in sy_ticks:
                ctx.moveTo(lpad, h - sy)
                ctx.lineTo(lpad - 5, h - sy)
            ctx.stroke()

            # Draw gridlines
            ctx.beginPath()
            ctx.lineWidth = 1
            ctx.setLineDash([2, 2])
            ctx.strokeStyle = '#ccc'
            for sx in sx_ticks:
                ctx.moveTo(sx, h - bpad)
                ctx.lineTo(sx, tpad)
            for sy in sy_ticks:
                ctx.moveTo(lpad, h - sy)
                ctx.lineTo(w - rpad, h - sy)
            ctx.stroke()
            ctx.setLineDash([])

            # Draw tick labels
            ctx.font = '11px verdana'
            ctx.fillStyle = 'black'
            ctx.textAlign = 'center'
            ctx.textBaseline = 'top'
            for x, sx in zip(x_ticks, sx_ticks):
                ctx.fillText(Date(int(x)).toLocaleTimeString('en-US', {hour12: False}), sx, h - bpad + 8)
            ctx.textAlign = 'end'
            ctx.textBaseline = 'middle'
            for y, sy in zip(y_ticks, sy_ticks):
                ctx.fillText(y, lpad - 8, h - sy)

            # Draw labels
            ctx.textAlign = 'center'
            if title:
                ctx.font = '20px verdana'
                ctx.textBaseline = 'top'
                ctx.fillText(title, w / 2, 5)
            if xlabel:
                ctx.font = '16px verdana'
                ctx.textBaseline = 'bottom'
                ctx.fillText(xlabel, w / 2, h - 5)
            if ylabel:
                if y2label:
                    # 1st label
                    ctx.save()
                    ctx.translate(0, h / 2)
                    ctx.rotate(-window.Math.PI / 2)
                    ctx.textAlign = 'right'
                    ctx.textBaseline = 'top'
                    ctx.fillStyle = lc
                    ctx.fillText(ylabel + ' ', 0, 5)
                    ctx.restore()
                    # separator
                    ctx.save()
                    ctx.translate(0, h / 2)
                    ctx.rotate(-window.Math.PI / 2)
                    ctx.textBaseline = 'top'
                    ctx.fillText('/', 0, 5)
                    ctx.restore()
                    # 2nd label
                    ctx.save()
                    ctx.translate(0, h / 2)
                    ctx.rotate(-window.Math.PI / 2)
                    ctx.textAlign = 'left'
                    ctx.textBaseline = 'top'
                    ctx.fillStyle = l2c
                    ctx.fillText(' ' + y2label, 0, 5)
                    ctx.restore()
                else:
                    ctx.save()
                    ctx.translate(0, h / 2)
                    ctx.rotate(-window.Math.PI / 2)
                    ctx.textBaseline = 'top'
                    ctx.fillStyle = lc
                    ctx.fillText(ylabel + ' ', 0, 5)
                    ctx.restore()

            # Draw axis
            ctx.beginPath()
            ctx.lineWidth = 1
            ctx.strokeStyle = '#444'
            ctx.moveTo(lpad, tpad)
            ctx.lineTo(lpad, h - bpad)
            ctx.lineTo(w - rpad, h - bpad)
            ctx.stroke()

            # Draw line
            if lc and lw:
                ctx.beginPath()
                ctx.lineWidth = lw
                ctx.strokeStyle = lc
                ctx.moveTo(sxdata[0], h - sydata[0])
                for x, y in zip(sxdata, sydata):
                    ctx.lineTo(x, h - y)
                ctx.stroke()
            #
            if l2c and lw:
                ctx.beginPath()
                ctx.lineWidth = lw
                ctx.strokeStyle = l2c
                ctx.moveTo(sxdata[0], h - sy2data[0])
                for x, y2 in zip(sxdata, sy2data):
                    ctx.lineTo(x, h - y2)
                ctx.stroke()

            # Draw markers
            if mc and ms:
                ctx.fillStyle = mc
                for x, y in zip(sxdata, sydata):
                    ctx.beginPath()
                    ctx.arc(x, h - y, ms / 2, 0, 2 * window.Math.PI)
                    ctx.fill()
            #
            if m2c and ms:
                ctx.fillStyle = m2c
                for x, y2 in zip(sxdata, sy2data):
                    ctx.beginPath()
                    ctx.arc(x, h - y2, ms / 2, 0, 2 * window.Math.PI)
                    ctx.fill()

        def _get_ticks(self, scale, t1, t2, prec=None, min_tick_dist=40):
            # Get tick unit
            for tick_unit in self._tick_units:
                if tick_unit * scale >= min_tick_dist:
                    break
            else:
                return []
            # Calculate tick values
            first_tick = window.Math.ceil(t1 / tick_unit) * tick_unit
            last_tick = window.Math.floor(t2 / tick_unit) * tick_unit
            ticks = []
            t = first_tick
            while t <= last_tick:
                ticks.append(t)
                t += tick_unit
            for i in range(len(ticks)):
                t = ticks[i].toPrecision() if prec is None else ticks[i].toPrecision(prec)
                if '.' in t:
                    t = t.replace(window.RegExp('[0]+$'), '')
                if t[-1] == '.':
                    t += '0'
                ticks[i] = t
            return ticks
