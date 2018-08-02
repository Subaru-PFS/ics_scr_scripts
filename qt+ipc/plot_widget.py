from matplotlib.figure import Figure
from matplotlib.backends.backend_qt5agg import FigureCanvas


class PlotWidget(FigureCanvas):

    def __init__(self, parent=None):

        super().__init__(Figure())

        self.setParent(parent)

        self.figure.autofmt_xdate()
        self.axes = self.figure.add_subplot(1, 1, 1)

        self.dataX = []
        self.dataY = []
        self.rangeX = None
        self.rangeY = None
        self.lineColor = 'C0'
        self.lineStyle = None
        self.lineWidth = 1.0
        self.markerStyle = 'o'
        self.markerSize = 4.0
        self.legend = ''
        self.titleX = ''
        self.titleY = ''
        self.title = ''
        self.grid = False
        self.dateTimeX = False

    @property
    def dataX1(self):

        return self.dataX

    @dataX1.setter
    def dataX1(self, dataX1):

        self.dataX = dataX1

    @property
    def dataY1(self):

        return self.dataY

    @dataY1.setter
    def dataY1(self, dataY1):

        self.dataY = dataY1

    @property
    def lineColor1(self):

        return self.lineColor

    @lineColor1.setter
    def lineColor1(self, lineColor1):

        self.lineColor = lineColor1

    @property
    def lineStyle1(self):

        return self.lineStyle

    @lineStyle1.setter
    def lineStyle1(self, lineStyle1):

        self.lineStyle = lineStyle1

    @property
    def lineWidth1(self):

        return self.lineWidth

    @lineWidth1.setter
    def lineWidth1(self, lineWidth1):

        self.lineWidth = lineWidth1

    @property
    def markerStyle1(self):

        return self.markerStyle

    @markerStyle1.setter
    def markerStyle1(self, markerStyle1):

        self.markerStyle = markerStyle1

    @property
    def markerSize1(self):

        return self.markerSize

    @markerSize1.setter
    def markerSize1(self, markerSize1):

        self.markerSize = markerSize1

    @property
    def legend1(self):

        return self.legend

    @legend1.setter
    def legend1(self, legend1):

        self.legend = legend1

    def plot(self):

        self._plot()
        self.draw()

    def _plot(self):

        self.axes.clear()
        self.axes.grid(self.grid)
        self.axes.set_title(self.title)
        self.axes.set_xlabel(self.titleX)
        self.axes.set_ylabel(self.titleY)
        if self.rangeX:
            minX, maxX = self.rangeX
            self.axes.set_xlim(minX, maxX)
        if self.rangeY:
            minY, maxY = self.rangeY
            self.axes.set_ylim(minY, maxY)
        if self.dateTimeX:
            self.axes.xaxis_date()
        if self.dataX and self.dataY:
            self.axes.plot(
                self.dataX,
                self.dataY,
                color=self.lineColor,
                linestyle=self.lineStyle,
                linewidth=self.lineWidth,
                marker=self.markerStyle,
                markersize=self.markerSize,
                label=self.legend
            )
        if self.legend:
            self.axes.legend(labelspacing=0.0)


# Programmatically define PlotWidget2 through PlotWidget20 classes
for n in range(1, 20):

    exec(
"""
class PlotWidget{0}(PlotWidget{1}):

    def __init__(self, parent=None):

        super().__init__(parent=parent)

        self.dataX{0} = []
        self.dataY{0} = []
        self.lineColor{0} = 'C{2}'
        self.lineStyle{0} = None
        self.lineWidth{0} = 1.0
        self.markerStyle{0} = 'o'
        self.markerSize{0} = 4.0
        self.legend{0} = ''

    def _plot(self):

        super()._plot()

        if (self.dataX{0} or self.dataY{0}) and (self.dataX or self.dataX{0}) and (self.dataY or self.dataY{0}):
            self.axes.plot(
                self.dataX{0} if self.dataX{0} else self.dataX,
                self.dataY{0} if self.dataY{0} else self.dataY,
                color=self.lineColor{0},
                linestyle=self.lineStyle{0},
                linewidth=self.lineWidth{0},
                marker=self.markerStyle{0},
                markersize=self.markerSize{0},
                label=self.legend{0}
            )
        if self.legend{0}:
            self.axes.legend(labelspacing=0.0)
""".format(n + 1, str(n) if n > 1 else '', n % 10)
        )


if __name__ == '__main__':

    import sys

    from PyQt5 import QtWidgets

    application = QtWidgets.QApplication(sys.argv)
    window = QtWidgets.QMainWindow()
    widget = PlotWidget(parent=window)
    window.show()
    sys.exit(application.exec_())
