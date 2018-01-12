from plot_widget import PlotWidget


class PlotWidget2(PlotWidget):

    def __init__(self, parent=None):

        super().__init__(parent=parent)

        self.dataY2 = []
        self.lineColor2 = 'b'
        self.lineStyle2 = '-'
        self.markerStyle2 = 'o'
        self.legend2 = ''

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
    def markerStyle1(self):

        return self.markerStyle

    @markerStyle1.setter
    def markerStyle1(self, markerStyle1):

        self.markerStyle = markerStyle1
        
    @property
    def legend1(self):

        return self.legend

    @legend1.setter
    def legend1(self, legend1):

        self.legend = legend1
        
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
        if self.dataX and self.dataY2:
            self.axes.plot(
                self.dataX,
                self.dataY2,
                color=self.lineColor2,
                linestyle=self.lineStyle2,
                marker=self.markerStyle2,
                label=self.legend2
            )
        if self.legend or self.legend2:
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
