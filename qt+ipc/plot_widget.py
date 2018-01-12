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
        self.lineColor = 'r'
        self.lineStyle = '-'
        self.markerStyle = 'o'
        self.legend = ''
        self.titleX = ''
        self.titleY = ''
        self.title = ''
        self.dateTimeX = False
        
    def plot(self):

        self.axes.clear()
        self.axes.grid(True)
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
                marker=self.markerStyle,
                label=self.legend
            )
        if self.legend:
            self.axes.legend()
        self.draw()


if __name__ == '__main__':

    import sys

    from PyQt5 import QtWidgets


    application = QtWidgets.QApplication(sys.argv)
    mainWindow = QtWidgets.QMainWindow()
    plotWidget = PlotWidget(parent=mainWindow)
    mainWindow.show()
    sys.exit(application.exec_())
