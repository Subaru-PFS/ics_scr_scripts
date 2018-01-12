# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'plot_widget_tester.ui'
#
# Created by: PyQt5 UI code generator 5.9.2
#
# WARNING! All changes made in this file will be lost!

from PyQt5 import QtCore, QtGui, QtWidgets

from plot_widget2 import PlotWidget2

class Ui_MainWindow(object):
    def setupUi(self, mainWindow):
        mainWindow.setObjectName("mainWindow")
        mainWindow.resize(800, 600)
        self.centralWidget = QtWidgets.QWidget(mainWindow)
        self.centralWidget.setObjectName("centralWidget")
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout(self.centralWidget)
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.verticalLayout_1 = QtWidgets.QVBoxLayout()
        self.verticalLayout_1.setObjectName("verticalLayout_1")
        self.widget = PlotWidget2(self.centralWidget)
        self.widget.setObjectName("widget")
        self.verticalLayout_1.addWidget(self.widget)
        self.pushButton = QtWidgets.QPushButton(self.centralWidget)
        self.pushButton.setObjectName("pushButton")
        self.verticalLayout_1.addWidget(self.pushButton)
        self.horizontalLayout_2.addLayout(self.verticalLayout_1)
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

        self.size = 100
        self.ui.widget.dateTimeX = True
        self.ui.widget.titleX = 'Time (UTC)'
        self.ui.widget.titleY = 'Temperature (℃)'
        self.ui.widget.legend = 'SV'
        self.ui.widget.legend2 = 'PV'
        
    def plot(self):

        import datetime, random, time
        epoch = datetime.date(1970, 1, 1).toordinal()
        self.ui.widget.dataX.append(epoch + time.time() / 86400.0)
        self.ui.widget.dataX = self.ui.widget.dataX[-self.size:]
        self.ui.widget.dataY.append(10.0 * random.random())
        self.ui.widget.dataY = self.ui.widget.dataY[-self.size:]
        self.ui.widget.dataY2.append(10.0 * random.random())
        self.ui.widget.dataY2 = self.ui.widget.dataY2[-self.size:]
        self.ui.widget.plot()

if __name__ == "__main__":
    import sys
    application = QtWidgets.QApplication(sys.argv)
    mainWindow = MainWindow()
    sys.exit(application.exec_())
