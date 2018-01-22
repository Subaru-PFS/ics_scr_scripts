from plot_widget import PlotWidget


class PlotWidget2(PlotWidget):

    def __init__(self, parent=None):

        super().__init__(parent=parent)

        self.dataY2 = []
        self.lineColor2 = 'b'
        self.lineStyle2 = '-'
        self.markerStyle2 = 'o'
        self.legend2 = ''

    def _plot(self):

        super()._plot()
        if self.dataX and self.dataY2:
            self.axes.plot(
                self.dataX,
                self.dataY2,
                color=self.lineColor2,
                linestyle=self.lineStyle2,
                marker=self.markerStyle2,
                label=self.legend2
            )
        if self.legend2:
            self.axes.legend()


if __name__ == '__main__':

    import sys

    from PyQt5 import QtWidgets


    application = QtWidgets.QApplication(sys.argv)
    window = QtWidgets.QMainWindow()
    widget = PlotWidget2(parent=window)
    window.show()
    sys.exit(application.exec_())
