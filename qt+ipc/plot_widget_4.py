from plot_widget_3 import PlotWidget3


class PlotWidget4(PlotWidget3):

    def __init__(self, parent=None):

        super().__init__(parent=parent)

        self.dataY4 = []
        self.lineColor4 = 'C3'
        self.lineStyle4 = None
        self.lineWidth4 = None
        self.markerStyle4 = 'o'
        self.markerSize4 = None
        self.legend4 = ''

    def _plot(self):

        super()._plot()
        if self.dataX and self.dataY4:
            self.axes.plot(
                self.dataX,
                self.dataY4,
                color=self.lineColor4,
                linestyle=self.lineStyle4,
                linewidth=self.lineWidth4,
                marker=self.markerStyle4,
                markersize=self.markerSize4,
                label=self.legend4
            )
        if self.legend4:
            self.axes.legend()


if __name__ == '__main__':

    import sys

    from PyQt5 import QtWidgets


    application = QtWidgets.QApplication(sys.argv)
    window = QtWidgets.QMainWindow()
    widget = PlotWidget4(parent=window)
    window.show()
    sys.exit(application.exec_())
