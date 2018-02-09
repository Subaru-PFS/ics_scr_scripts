from plot_widget import PlotWidget


class PlotWidget2Y(PlotWidget):

    def __init__(self, parent=None):

        super().__init__(parent=parent)

        self.axes2 = self.axes.twinx()
        self.rangeRY = None
        self.titleRY = ''
        self.gridRY = False

        self.dataX2 = []
        self.dataY2 = []
        self.rightY2 = True
        self.lineColor2 = 'C1'
        self.lineStyle2 = None
        self.lineWidth2 = 1.0
        self.markerStyle2 = 'o'
        self.markerSize2 = 4.0
        self.legend2 = ''

    def _plot(self):

        self.axes2.clear()
        super()._plot()
        self.axes2.grid(self.gridRY)
        self.axes2.set_ylabel(self.titleRY)
        if self.rangeRY:
            minY, maxY = self.rangeRY
            self.axes2.set_ylim(minY, maxY)
        axes = self.axes2 if self.rightY2 else self.axes
        if (self.dataX2 or self.dataY2) and (self.dataX or self.dataX2) and (self.dataY or self.dataY2):
            axes.plot(
                self.dataX2 if self.dataX2 else self.dataX,
                self.dataY2 if self.dataY2 else self.dataY,
                color=self.lineColor2,
                linestyle=self.lineStyle2,
                linewidth=self.lineWidth2,
                marker=self.markerStyle2,
                markersize=self.markerSize2,
                label=self.legend2
            )
        if self.legend2:
            lines2 = self.axes2.get_lines()
            if lines2:
                lines = [line for line in self.axes.get_lines() + lines2 if not line.get_label().startswith('_')]
                labels = [line.get_label() for line in lines]
                self.axes.legend(lines, labels, labelspacing=0.0)
            else:
                self.axes.legend(labelspacing=0.0)


# Programmatically define PlotWidget2Y3 through PlotWidget2Y10 classes
for n in range(2, 10):

    exec(
"""
class PlotWidget2Y{0}(PlotWidget2Y{1}):

    def __init__(self, parent=None):

        super().__init__(parent=parent)
        self.rightY{2} = False

        self.dataX{0} = []
        self.dataY{0} = []
        self.rightY{0} = True
        self.lineColor{0} = 'C{2}'
        self.lineStyle{0} = None
        self.lineWidth{0} = 1.0
        self.markerStyle{0} = 'o'
        self.markerSize{0} = 4.0
        self.legend{0} = ''

    def _plot(self):

        super()._plot()

        axes = self.axes2 if self.rightY{0} else self.axes
        if (self.dataX{0} or self.dataY{0}) and (self.dataX or self.dataX{0}) and (self.dataY or self.dataY{0}):
            axes.plot(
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
            lines2 = self.axes2.get_lines()
            if lines2:
                lines = [line for line in self.axes.get_lines() + lines2 if not line.get_label().startswith('_')]
                labels = [line.get_label() for line in lines]
                self.axes.legend(lines, labels, labelspacing=0.0)
            else:
                self.axes.legend(labelspacing=0.0)
""".format(n + 1, str(n) if n > 2 else '', n)
        )


if __name__ == '__main__':

    import sys

    from PyQt5 import QtWidgets

    application = QtWidgets.QApplication(sys.argv)
    window = QtWidgets.QMainWindow()
    widget = PlotWidget2Y(parent=window)
    window.show()
    sys.exit(application.exec_())
