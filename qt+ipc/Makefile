PYUIC = pyuic5
PYUICFLAGS = -x

%.py:	%.ui
	$(PYUIC) $(PYUICFLAGS) -o $@ $<

TARGETS = smc_hrz_widget.py smc_hrz_plot_widget.py scr_flow_monitor_widget.py sps_flow_monitor_widget.py er_flow_monitor_widget.py scr_flow_control_widget.py sps_flow_control_widget.py scr_tcs_control_widget.py scr_tcs_monitor_widget.py scr_tcs_plot_widget.py scr_sps_tcs_window.py scr_sps_er_facility_temperature_plot_widget.py scr_sps_er_facility_flow_rate_plot_widget.py scr_sps_lytron_temperature_plot_widget.py scr_sps_lytron_flow_rate_plot_widget.py scr_flow_temperature_plot_widget.py scr_flow_rate_pressure_plot_widget.py sps_flow_temperature_plot_widget.py sps_flow_rate_pressure_plot_widget.py scr_sps_power_control_widget.py

GENERATED_FILES =

GENERATED_DIRECTORIES = __pycache__

all:	$(TARGETS)

distclean:	clean
	$(RM) -r $(GENERATED_DIRECTORIES)
	$(RM) $(TARGETS) dependencies

clean:
	$(RM) *.o $(GENERATED_FILES) *~

smc_hrz_plot_widget.py:	smc_hrz_plot_widget.ui Makefile
	$(PYUIC) $(PYUICFLAGS) -o $@ $<
	sed -e '/from PyQt5/a from plot_widget import PlotWidget2' -e 's/\(self.plotWidget = \)QtWidgets.QWidget\((self.groupBox)\)/\1PlotWidget2\2/g' < $@ > $@.sed
	mv $@.sed $@

scr_tcs_plot_widget.py:	scr_tcs_plot_widget.ui Makefile
	$(PYUIC) $(PYUICFLAGS) -o $@ $<
	sed -e '/from PyQt5/a from plot_widget import PlotWidget20' -e 's/\(self.plotWidget = \)QtWidgets.QWidget\((self.groupBox)\)/\1PlotWidget20\2/g' < $@ > $@.sed
	mv $@.sed $@








scr_sps_er_facility_temperature_plot_widget.py:	scr_sps_er_facility_temperature_plot_widget.ui Makefile
	$(PYUIC) $(PYUICFLAGS) -o $@ $<
	sed -e '/from PyQt5/a from plot_widget import PlotWidget8' -e 's/\(self.plotWidget = \)QtWidgets.QWidget\((self.groupBox)\)/\1PlotWidget8\2/g' < $@ > $@.sed
	mv $@.sed $@

scr_sps_er_facility_flow_rate_plot_widget.py:	scr_sps_er_facility_flow_rate_plot_widget.ui Makefile
	$(PYUIC) $(PYUICFLAGS) -o $@ $<
	sed -e '/from PyQt5/a from plot_widget import PlotWidget8' -e 's/\(self.plotWidget = \)QtWidgets.QWidget\((self.groupBox)\)/\1PlotWidget8\2/g' < $@ > $@.sed
	mv $@.sed $@

scr_sps_lytron_temperature_plot_widget.py:	scr_sps_lytron_temperature_plot_widget.ui Makefile
	$(PYUIC) $(PYUICFLAGS) -o $@ $<
	sed -e '/from PyQt5/a from plot_widget import PlotWidget4' -e 's/\(self.plotWidget = \)QtWidgets.QWidget\((self.groupBox)\)/\1PlotWidget4\2/g' < $@ > $@.sed
	mv $@.sed $@

scr_sps_lytron_flow_rate_plot_widget.py:	scr_sps_lytron_flow_rate_plot_widget.ui Makefile
	$(PYUIC) $(PYUICFLAGS) -o $@ $<
	sed -e '/from PyQt5/a from plot_widget import PlotWidget2' -e 's/\(self.plotWidget = \)QtWidgets.QWidget\((self.groupBox)\)/\1PlotWidget2\2/g' < $@ > $@.sed
	mv $@.sed $@

scr_flow_temperature_plot_widget.py:	scr_flow_temperature_plot_widget.ui Makefile
	$(PYUIC) $(PYUICFLAGS) -o $@ $<
	sed -e '/from PyQt5/a from plot_widget import PlotWidget6' -e 's/\(self.plotWidget = \)QtWidgets.QWidget\((self.groupBox)\)/\1PlotWidget6\2/g' < $@ > $@.sed
	mv $@.sed $@

scr_flow_rate_pressure_plot_widget.py:	scr_flow_rate_pressure_plot_widget.ui Makefile
	$(PYUIC) $(PYUICFLAGS) -o $@ $<
	sed -e '/from PyQt5/a from plot_widget_2y import PlotWidget2Y6' -e 's/\(self.plotWidget = \)QtWidgets.QWidget\((self.groupBox)\)/\1PlotWidget2Y6\2/g' < $@ > $@.sed
	mv $@.sed $@

sps_flow_temperature_plot_widget.py:	sps_flow_temperature_plot_widget.ui Makefile
	$(PYUIC) $(PYUICFLAGS) -o $@ $<
	sed -e '/from PyQt5/a from plot_widget import PlotWidget9' -e 's/\(self.plotWidget = \)QtWidgets.QWidget\((self.groupBox)\)/\1PlotWidget9\2/g' < $@ > $@.sed
	mv $@.sed $@

sps_flow_rate_pressure_plot_widget.py:	sps_flow_rate_pressure_plot_widget.ui Makefile
	$(PYUIC) $(PYUICFLAGS) -o $@ $<
	sed -e '/from PyQt5/a from plot_widget_2y import PlotWidget2Y9' -e 's/\(self.plotWidget = \)QtWidgets.QWidget\((self.groupBox)\)/\1PlotWidget2Y9\2/g' < $@ > $@.sed
	mv $@.sed $@

# DO NOT DELETE
