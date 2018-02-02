PYUIC = pyuic5
PYUICFLAGS = -x

%.py:	%.ui
	$(PYUIC) $(PYUICFLAGS) -o $@ $<

TARGETS = smc_hrz_widget.py smc_hrz_plot_widget.py scr_flow_monitor_widget.py sps_flow_monitor_widget.py er_flow_monitor_widget.py scr_flow_control_widget.py sps_flow_control_widget.py scr_tcs_control_widget.py scr_tcs_monitor_widget.py scr_tcs_plot_widget.py scr_sps_tcs_window.py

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
	sed -e '/from PyQt5/a from plot_widget import PlotWidget10' -e 's/\(self.plotWidget = \)QtWidgets.QWidget\((self.groupBox)\)/\1PlotWidget10\2/g' < $@ > $@.sed
	mv $@.sed $@

# DO NOT DELETE
