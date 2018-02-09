from PyQt5 import QtCore, QtGui, QtWidgets

from plot_widget_2y import PlotWidget2Y4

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
        self.widget = PlotWidget2Y4(self.centralWidget)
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

        self.data_size = 60
        self.ui.widget.dateTimeX = True
        self.ui.widget.titleX = 'Time (UTC)'
        self.ui.widget.titleY = 'Temperature (℃)'
        self.ui.widget.titleRY = 'Flow Rate (ℓ/m)'
        self.ui.widget.legend = 'Temperature 1'
        self.ui.widget.legend2 = 'Flow Rate 1'
        self.ui.widget.rightY2 = True
        self.ui.widget.legend3 = 'Temperature 2'
        self.ui.widget.legend4 = 'Flow Rate 2'
        self.ui.widget.rightY4 = True
        
    def plot(self):

        import datetime
        import random
        import time
        self.ui.widget.dataX.append(datetime.datetime.utcfromtimestamp(time.time()))
        self.ui.widget.dataX = self.ui.widget.dataX[-self.data_size:]
        self.ui.widget.dataY.append(10.0 * random.random() - 5.0)
        self.ui.widget.dataY = self.ui.widget.dataY[-self.data_size:]
        self.ui.widget.dataY2.append(40.0 * random.random())
        self.ui.widget.dataY2 = self.ui.widget.dataY2[-self.data_size:]
        self.ui.widget.dataY3.append(10.0 * random.random() - 5.0)
        self.ui.widget.dataY3 = self.ui.widget.dataY3[-self.data_size:]
        self.ui.widget.dataY4.append(40.0 * random.random())
        self.ui.widget.dataY4 = self.ui.widget.dataY4[-self.data_size:]
        self.ui.widget.plot()

if __name__ == "__main__":
    import sys
    application = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    sys.exit(application.exec_())
