PYUIC = pyuic5
PYUICFLAGS = -x

%.py:	%.ui
	$(PYUIC) $(PYUICFLAGS) -o $@ $<

TARGETS = smc_hrz_widget.py scr_flow_monitor_widget.py sps_flow_monitor_widget.py er_flow_monitor_widget.py scr_flow_control_widget.py sps_flow_control_widget.py scr_tcs_widget.py scr_sps_tcs_window.py

GENERATED_FILES =

GENERATED_DIRECTORIES = __pycache__

all:	$(TARGETS)

distclean:	clean
	$(RM) -r $(GENERATED_DIRECTORIES)
	$(RM) $(TARGETS) dependencies

clean:
	$(RM) *.o $(GENERATED_FILES) *~

# DO NOT DELETE
