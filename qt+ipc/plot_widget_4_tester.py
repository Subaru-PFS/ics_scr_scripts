from PyQt5 import QtCore, QtGui, QtWidgets

from plot_widget import PlotWidget4

class Ui_MainWindow(object):
    def setupUi(self, mainWindow):
        mainWindow.setObjectName("mainWindow")
        mainWindow.resize(800, 600)
        self.centralWidget = QtWidgets.QWidget(mainWindow)
        self.centralWidget.setObjectName("centralWidget")
        self.horizontalLayout = QtWidgets.QHBoxLayout(self.centralWidget)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.verticalLayout = QtWidgets.QVBoxLayout()
        self.verticalLayout.setObjectName("verticalLayout")
        self.widget = PlotWidget4(self.centralWidget)
        self.widget.setObjectName("widget")
        self.verticalLayout.addWidget(self.widget)
        self.pushButton = QtWidgets.QPushButton(self.centralWidget)
        self.pushButton.setObjectName("pushButton")
        self.verticalLayout.addWidget(self.pushButton)
        self.horizontalLayout.addLayout(self.verticalLayout)
        mainWindow.setCentralWidget(self.centralWidget)
        self.menuBar = QtWidgets.QMenuBar(mainWindow)
        self.menuBar.setGeometry(QtCore.QRect(0, 0, 800, 19))
        self.menuBar.setObjectName("menuBar")
        mainWindow.setMenuBar(self.menuBar)
        self.statusBar = QtWidgets.QStatusBar(mainWindow)
        self.statusBar.setObjectName("statusBar")
        mainWindow.setStatusBar(self.statusBar)

        self.retranslateUi(mainWindow)
        QtCore.QMetaObject.connectSlotsByName(mainWindow)

    def retranslateUi(self, mainWindow):
        _translate = QtCore.QCoreApplication.translate
        mainWindow.setWindowTitle(_translate("mainWindow", "MainWindow"))
        self.pushButton.setText(_translate("mainWindow", "PushButton"))


class MainWindow(QtWidgets.QMainWindow):

    def __init__(self):

        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setupPlot()
        self.show()
        self.ui.pushButton.clicked.connect(self.plot)

    def setupPlot(self):

        self.data_size = 100
        self.ui.widget.grid = True
        self.ui.widget.dateTimeX = True
        self.ui.widget.titleX = 'Time (UTC)'
        self.ui.widget.titleY = 'Temperature (℃)'
        self.ui.widget.legend = 'RTD1'
        self.ui.widget.legend2 = 'RTD2'
        self.ui.widget.legend3 = 'RTD3'
        self.ui.widget.legend4 = 'RTD4'
        
    def plot(self):

        import datetime, random, time
        epoch = datetime.date(1970, 1, 1).toordinal()
        self.ui.widget.dataX.append(epoch + time.time() / 86400.0)
        self.ui.widget.dataX = self.ui.widget.dataX[-self.data_size:]
        self.ui.widget.dataY.append(10.0 * random.random() - 5.0)
        self.ui.widget.dataY = self.ui.widget.dataY[-self.data_size:]
        self.ui.widget.dataY2.append(10.0 * random.random() - 5.0)
        self.ui.widget.dataY2 = self.ui.widget.dataY2[-self.data_size:]
        self.ui.widget.dataY3.append(10.0 * random.random() - 5.0)
        self.ui.widget.dataY3 = self.ui.widget.dataY3[-self.data_size:]
        self.ui.widget.dataY4.append(10.0 * random.random() - 5.0)
        self.ui.widget.dataY4 = self.ui.widget.dataY4[-self.data_size:]
        self.ui.widget.plot()

if __name__ == "__main__":
    import sys
    application = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    sys.exit(application.exec_())
