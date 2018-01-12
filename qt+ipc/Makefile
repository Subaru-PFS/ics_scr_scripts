PYUIC = pyuic5
PYUICFLAGS = -x

%.py:	%.ui
	$(PYUIC) $(PYUICFLAGS) -o $@ $<

TARGETS = smc_hrz_gui_window.py scr_flow_monitor_gui_window.py sps_flow_monitor_gui_window.py er_flow_monitor_gui_window.py scr_flow_control_gui_window.py sps_flow_control_gui_window.py scr_ccs_gui_window.py

GENERATED_FILES =

GENERATED_DIRECTORIES = __pycache__

all:	$(TARGETS)

distclean:	clean
	$(RM) -r $(GENERATED_DIRECTORIES)
	$(RM) $(TARGETS) dependencies

clean:
	$(RM) *.o $(GENERATED_FILES) *~

# DO NOT DELETE
