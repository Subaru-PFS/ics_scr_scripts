from plot_widget_2 import PlotWidget2


class PlotWidget3(PlotWidget2):

    def __init__(self, parent=None):

        super().__init__(parent=parent)

        self.dataY3 = []
        self.lineColor3 = 'C2'
        self.lineStyle3 = None
        self.lineWidth3 = None
        self.markerStyle3 = 'o'
        self.markerSize3 = None
        self.legend3 = ''

    def _plot(self):

        super()._plot()
        if self.dataX and self.dataY3:
            self.axes.plot(
                self.dataX,
                self.dataY3,
                color=self.lineColor3,
                linestyle=self.lineStyle3,
                linewidth=self.lineWidth3,
                marker=self.markerStyle3,
                markersize=self.markerSize3,
                label=self.legend3
            )
        if self.legend3:
            self.axes.legend()


if __name__ == '__main__':

    import sys

    from PyQt5 import QtWidgets


    application = QtWidgets.QApplication(sys.argv)
    window = QtWidgets.QMainWindow()
    widget = PlotWidget3(parent=window)
    window.show()
    sys.exit(application.exec_())
