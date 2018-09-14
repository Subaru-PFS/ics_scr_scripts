CC = cc
CPPFLAGS = -I$(PYTHON_INCLUDE) -I$(PYBIND11_INCLUDE) -I$(YAML_CPP_INCLUDE) -I$(SPDLOG_INCLUDE) -I$(BOOST_INCLUDE) -I$(ICE_INCLUDE) -I$(RPCLIB_INCLUDE) -DBOOST_NO_AUTO_PTR -DNDEBUG
CFLAGS = -pedantic -O3 -fPIC -pthread -Wall -Wextra
CXX = c++
CXXFLAGS = -pedantic -std=c++17 -O3 -fPIC -pthread -Wall -Wextra
LDFLAGS = -L$(YAML_CPP_LIB) -Xlinker -rpath -Xlinker $(YAML_CPP_LIB) -lyaml-cpp

COMPILE.cc = $(CXX) $(CXXFLAGS) $(CPPFLAGS) -c
LINK.cc = $(CXX) $(CXXFLAGS) $(LDFLAGS)

%.o:	%.cc
	$(COMPILE.cc) -o $@ $<

TARGETS = keys_scpi_tester keys_alarm_tester keys_34972a_34901a_tester keys_34972a_34901a_simulator smc_modbus_tester smc_hrs_tester smc_hrz_tester closed_loop_tester open_loop_logger step_response_logger digi_client_tester smc_modbus.so smc_hrs.so smc_hrz.so smc_modbus_boost.so smc_hrs_boost.so smc_hrz_boost.so smc_hrz_simulator etn_pdu_tester etn_pdu_simulator etn_pdu8_simulator aa_actuated_valve_tester aa_actuated_valve_simulator scr_simulator sensatronics_tester $(IPC_TARGETS) $(ICE_TARGETS) $(RPCLIB_TARGETS)

IPC_TARGETS = keys_34972a_34901a_ipc_server keys_34972a_34901a_ipc_client keys_34972a_34901a_ipc.so smc_hrz_ipc_server smc_hrz_ipc_client smc_hrz_ipc.so scr_tcs1_ipc_server scr_tcs1_ipc.so scr_tcs_ipc_server scr_tcs_ipc.so etn_pdu_ipc_server etn_pdu8_ipc_server etn_pdu_ipc_client etn_pdu_ipc.so aa_actuated_valve_ipc_server aa_actuated_valve_ipc_overlay_tester mhs_enu_ipc.so std_array.so std_ctime.so ipc_resource_allocator ipc_resource_remover ipc_resource_printer

ICE_TARGETS = keys_scpi_ice_server keys_scpi_ice_client keys_scpi_ice_ice.py smc_hrs_ice_server smc_hrs_ice_client smc_hrs_ice_ice.py smc_hrz_ice_server smc_hrz_ice_client smc_hrz_ice_ice.py etn_pdu_ice_server etn_pdu_ice_client etn_pdu_ice_ice.py closed_loop_ice_client

RPCLIB_TARGETS = keys_scpi_rpclib_server keys_scpi_rpclib_client smc_hrs_rpclib_server0 smc_hrs_rpclib_server smc_hrs_rpclib_client smc_hrz_rpclib_server smc_hrz_rpclib_client smc_2hrz_rpclib_client etn_pdu_rpclib_server etn_pdu_rpclib_client

GENERATED_FILES = etn_pdu8_simulator.cc etn_pdu8_ipc_server.cc keys_scpi_ice.hh keys_scpi_ice.cc keys_scpi_iceI.hh keys_scpi_iceI.cc keys_scpi_ice_ice.py smc_hrs_ice.hh smc_hrs_ice.cc smc_hrs_iceI.hh smc_hrs_iceI.cc smc_hrs_ice_ice.py smc_hrz_ice.hh smc_hrz_ice.cc smc_hrz_iceI.hh smc_hrz_iceI.cc smc_hrz_ice_ice.py etn_pdu_ice.hh etn_pdu_ice.cc etn_pdu_iceI.hh etn_pdu_iceI.cc etn_pdu_ice_ice.py

GENERATED_DIRECTORIES = __pycache__ SMC KEYS ETN

PYTHON_ROOT = $(HOME)/miniconda3
PYTHON_INCLUDE = $(PYTHON_ROOT)/include/python3.7m
PYTHON_LIB = $(PYTHON_ROOT)/lib

PYBIND11_ROOT = $(HOME)/src/pybind11
PYBIND11_INCLUDE = $(PYBIND11_ROOT)/include

SPDLOG_ROOT = $(HOME)/src/spdlog
SPDLOG_INCLUDE = $(SPDLOG_ROOT)/include

YAML_CPP_ROOT = $(HOME)/src/yaml-cpp
YAML_CPP_INCLUDE = $(YAML_CPP_ROOT)/include
YAML_CPP_LIB = $(YAML_CPP_ROOT)

BOOST_ROOT = /opt/boost/1.68.0
BOOST_INCLUDE = $(BOOST_ROOT)/include
BOOST_LIB = $(BOOST_ROOT)/lib

ICE_ROOT = /opt/Ice-3.7.1
ICE_INCLUDE = $(ICE_ROOT)/include
ICE_LIB = $(ICE_ROOT)/lib/x86_64-linux-gnu

RPCLIB_ROOT = $(HOME)/src/rpclib
RPCLIB_INCLUDE = $(RPCLIB_ROOT)/include
RPCLIB_LIB = $(RPCLIB_ROOT)

all:	$(TARGETS)

distclean:	clean
	$(RM) -r $(GENERATED_DIRECTORIES)
	$(RM) $(TARGETS) dependencies

clean:
	$(RM) *.o $(GENERATED_FILES) *~

-include dependencies

dependencies:
	-@ cat /dev/null > $@; \
	for f in *.cc; \
	do \
		$(COMPILE.cc) -MM -MG $$f >> $@; \
	done; \
	true

### Class/device tests

keys_scpi_tester:	keys_scpi_tester.o signal_exception.o
	$(LINK.cc) -o $@ keys_scpi_tester.o signal_exception.o

keys_alarm_tester:	keys_alarm_tester.o signal_exception.o
	$(LINK.cc) -o $@ keys_alarm_tester.o signal_exception.o

keys_34972a_34901a_tester:	keys_34972a_34901a_tester.o signal_exception.o
	$(LINK.cc) -o $@ keys_34972a_34901a_tester.o signal_exception.o

smc_modbus_tester:	smc_modbus_tester.o smc_modbus.o signal_exception.o
	$(LINK.cc) -o $@ smc_modbus_tester.o smc_modbus.o signal_exception.o

smc_hrs_tester:	smc_hrs_tester.o smc_modbus.o signal_exception.o
	$(LINK.cc) -o $@ smc_hrs_tester.o smc_modbus.o signal_exception.o

smc_hrz_tester:	smc_hrz_tester.o smc_modbus.o signal_exception.o
	$(LINK.cc) -o $@ smc_hrz_tester.o smc_modbus.o signal_exception.o

digi_client_tester:	digi_client_tester.o smc_modbus.o signal_exception.o
	$(LINK.cc) -o $@ digi_client_tester.o smc_modbus.o signal_exception.o

etn_pdu_tester:	etn_pdu_tester.o
	$(LINK.cc) -o $@ etn_pdu_tester.o

aa_actuated_valve_tester:	aa_actuated_valve_tester.o
	$(LINK.cc) -o $@ aa_actuated_valve_tester.o

### Measurements

closed_loop_tester:	closed_loop_tester.o pid_controller.o smc_modbus.o signal_exception.o
	$(LINK.cc) -o $@ closed_loop_tester.o pid_controller.o smc_modbus.o signal_exception.o

open_loop_logger:	open_loop_logger.o smc_modbus.o signal_exception.o
	$(LINK.cc) -o $@ open_loop_logger.o smc_modbus.o signal_exception.o

step_response_logger:	step_response_logger.o smc_modbus.o signal_exception.o
	$(LINK.cc) -o $@ step_response_logger.o smc_modbus.o signal_exception.o

### Simulators

keys_34972a_34901a_simulator:	keys_34972a_34901a_simulator.o signal_exception.o
	$(LINK.cc) -o $@ keys_34972a_34901a_simulator.o signal_exception.o -lrt

smc_hrz_simulator:	smc_hrz_simulator.o smc_modbus_master.o signal_exception.o
	$(LINK.cc) -o $@ smc_hrz_simulator.o smc_modbus_master.o signal_exception.o -lrt

aa_actuated_valve_simulator:	aa_actuated_valve_simulator.o signal_exception.o
	$(LINK.cc) -o $@ aa_actuated_valve_simulator.o signal_exception.o -lrt

etn_pdu_simulator:	etn_pdu_simulator.o signal_exception.o
	$(LINK.cc) -o $@ etn_pdu_simulator.o signal_exception.o -lrt

etn_pdu8_simulator:	etn_pdu8_simulator.o signal_exception.o
	$(LINK.cc) -o $@ etn_pdu8_simulator.o signal_exception.o -lrt

etn_pdu8_simulator.o:	etn_pdu8_simulator.cc

etn_pdu8_simulator.cc:	etn_pdu_simulator.cc
	sed -e 's/"etn1"/"etn2"/g' -e 's/server<16>/server<8>/g' < $< > $@

scr_simulator:	scr_simulator.o signal_exception.o
	$(LINK.cc) -o $@ scr_simulator.o signal_exception.o -lrt

sensatronics_tester:	sensatronics_tester.o
	$(LINK.cc) -o $@ sensatronics_tester.o

### Boost IPC

keys_34972a_34901a_ipc_server:	keys_34972a_34901a_ipc_server.o signal_exception.o
	$(LINK.cc) -o $@ keys_34972a_34901a_ipc_server.o signal_exception.o -lrt

keys_34972a_34901a_ipc_client:	keys_34972a_34901a_ipc_client.o signal_exception.o
	$(LINK.cc) -o $@ keys_34972a_34901a_ipc_client.o signal_exception.o -lrt

smc_hrz_ipc_server:	smc_hrz_ipc_server.o smc_modbus.o signal_exception.o
	$(LINK.cc) -o $@ smc_hrz_ipc_server.o smc_modbus.o signal_exception.o -lrt

smc_hrz_ipc_client:	smc_hrz_ipc_client.o signal_exception.o
	$(LINK.cc) -o $@ smc_hrz_ipc_client.o signal_exception.o -lrt

scr_tcs1_ipc_server:	scr_tcs1_ipc_server.o pid_controller.o signal_exception.o
	$(LINK.cc) -o $@ scr_tcs1_ipc_server.o pid_controller.o signal_exception.o -lrt

scr_tcs_ipc_server:	scr_tcs_ipc_server.o pid_controller.o signal_exception.o
	$(LINK.cc) -o $@ scr_tcs_ipc_server.o pid_controller.o signal_exception.o -lrt

etn_pdu_ipc_server:	etn_pdu_ipc_server.o signal_exception.o
	$(LINK.cc) -o $@ etn_pdu_ipc_server.o signal_exception.o -lrt

etn_pdu8_ipc_server:	etn_pdu8_ipc_server.o signal_exception.o
	$(LINK.cc) -o $@ etn_pdu8_ipc_server.o signal_exception.o -lrt

etn_pdu8_ipc_server.o:	etn_pdu8_ipc_server.cc

etn_pdu8_ipc_server.cc:	etn_pdu_ipc_server.cc
	sed -e 's/"etn1"/"etn2"/g' -e 's/ETN::PDU<16>/ETN::PDU<8>/g' < $< > $@

etn_pdu_ipc_client:	etn_pdu_ipc_client.o signal_exception.o
	$(LINK.cc) -o $@ etn_pdu_ipc_client.o signal_exception.o -lrt

aa_actuated_valve_ipc_server:	aa_actuated_valve_ipc_server.o signal_exception.o
	$(LINK.cc) -o $@ aa_actuated_valve_ipc_server.o signal_exception.o -lrt

aa_actuated_valve_ipc_overlay_tester:	aa_actuated_valve_ipc_overlay_tester.o
	$(LINK.cc) -o $@ aa_actuated_valve_ipc_overlay_tester.o -lrt

ipc_resource_allocator:	ipc_resource_allocator.o
	$(LINK.cc) -o $@ ipc_resource_allocator.o -lrt

ipc_resource_remover:	ipc_resource_remover.o
	$(LINK.cc) -o $@ ipc_resource_remover.o -lrt

ipc_resource_printer:	ipc_resource_printer.o
	$(LINK.cc) -o $@ ipc_resource_printer.o -lrt

### ZeroC Ice

keys_scpi_ice_server:	keys_scpi_ice_server.o keys_scpi_ice.o signal_exception.o
	$(LINK.cc) -o $@ keys_scpi_ice_server.o keys_scpi_ice.o signal_exception.o \
		-L$(BOOST_LIB) -Xlinker -rpath -Xlinker $(BOOST_LIB) -lboost_thread -lboost_system \
		-L$(ICE_LIB) -Xlinker -rpath -Xlinker $(ICE_LIB) -lIce++11

keys_scpi_ice_server.o:	keys_scpi_ice_server.cc keys_scpi_ice.hh keys_scpi_ice.cc keys_scpi_iceI.hh keys_scpi_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -o $@ keys_scpi_ice_server.cc

keys_scpi_ice_client:	keys_scpi_ice_client.o keys_scpi_ice.o signal_exception.o
	$(LINK.cc) -o $@ keys_scpi_ice_client.o keys_scpi_ice.o signal_exception.o \
		-L$(ICE_LIB) -Xlinker -rpath -Xlinker $(ICE_LIB) -lIce++11

keys_scpi_ice_client.o:	keys_scpi_ice_client.cc keys_scpi_ice.hh keys_scpi_ice.cc keys_scpi_iceI.hh keys_scpi_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -o $@ keys_scpi_ice_client.cc

keys_scpi_ice.o:	keys_scpi_ice.hh keys_scpi_ice.cc keys_scpi_iceI.hh keys_scpi_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -I. -o $@ keys_scpi_ice.cc

keys_scpi_ice.hh keys_scpi_ice.cc keys_scpi_iceI.hh keys_scpi_iceI.cc:	keys_scpi_ice.ice
	$(RM) keys_scpi_ice.hh keys_scpi_ice.cc keys_scpi_iceI.hh keys_scpi_iceI.cc
	$(ICE_ROOT)/bin/slice2cpp --header-ext hh --source-ext cc --impl-c++11 $<

keys_scpi_ice_ice.py:	keys_scpi_ice.ice
	$(RM) keys_scpi_ice_ice.py
	$(ICE_ROOT)/bin/slice2py $<

smc_hrs_ice_server:	smc_hrs_ice_server.o smc_hrs_ice.o smc_modbus.o signal_exception.o
	$(LINK.cc) -o $@ smc_hrs_ice_server.o smc_hrs_ice.o smc_modbus.o signal_exception.o \
		-L$(BOOST_LIB) -Xlinker -rpath -Xlinker $(BOOST_LIB) -lboost_thread -lboost_system \
		-L$(ICE_LIB) -Xlinker -rpath -Xlinker $(ICE_LIB) -lIce++11

smc_hrs_ice_server.o:	smc_hrs_ice_server.cc smc_hrs_ice.hh smc_hrs_ice.cc smc_hrs_iceI.hh smc_hrs_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -o $@ smc_hrs_ice_server.cc

smc_hrs_ice_client:	smc_hrs_ice_client.o smc_hrs_ice.o signal_exception.o
	$(LINK.cc) -o $@ smc_hrs_ice_client.o smc_hrs_ice.o signal_exception.o \
		-L$(ICE_LIB) -Xlinker -rpath -Xlinker $(ICE_LIB) -lIce++11

smc_hrs_ice_client.o:	smc_hrs_ice_client.cc smc_hrs_ice.hh smc_hrs_ice.cc smc_hrs_iceI.hh smc_hrs_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -o $@ smc_hrs_ice_client.cc

smc_hrs_ice.o:	smc_hrs_ice.hh smc_hrs_ice.cc smc_hrs_iceI.hh smc_hrs_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -I. -o $@ smc_hrs_ice.cc

smc_hrs_ice.hh smc_hrs_ice.cc smc_hrs_iceI.hh smc_hrs_iceI.cc:	smc_hrs_ice.ice
	$(RM) smc_hrs_ice.hh smc_hrs_ice.cc smc_hrs_iceI.hh smc_hrs_iceI.cc
	$(ICE_ROOT)/bin/slice2cpp --header-ext hh --source-ext cc --impl-c++11 $<

smc_hrs_ice_ice.py:	smc_hrs_ice.ice
	$(RM) smc_hrs_ice_ice.py
	$(ICE_ROOT)/bin/slice2py $<

smc_hrz_ice_server:	smc_hrz_ice_server.o smc_hrz_ice.o smc_modbus.o signal_exception.o
	$(LINK.cc) -o $@ smc_hrz_ice_server.o smc_hrz_ice.o smc_modbus.o signal_exception.o \
		-L$(BOOST_LIB) -Xlinker -rpath -Xlinker $(BOOST_LIB) -lboost_thread -lboost_system \
		-L$(ICE_LIB) -Xlinker -rpath -Xlinker $(ICE_LIB) -lIce++11

smc_hrz_ice_server.o:	smc_hrz_ice_server.cc smc_hrz_ice.hh smc_hrz_ice.cc smc_hrz_iceI.hh smc_hrz_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -o $@ smc_hrz_ice_server.cc

smc_hrz_ice_client:	smc_hrz_ice_client.o smc_hrz_ice.o signal_exception.o
	$(LINK.cc) -o $@ smc_hrz_ice_client.o smc_hrz_ice.o signal_exception.o \
		-L$(ICE_LIB) -Xlinker -rpath -Xlinker $(ICE_LIB) -lIce++11

smc_hrz_ice_client.o:	smc_hrz_ice_client.cc smc_hrz_ice.hh smc_hrz_ice.cc smc_hrz_iceI.hh smc_hrz_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -o $@ smc_hrz_ice_client.cc

smc_hrz_ice.o:	smc_hrz_ice.hh smc_hrz_ice.cc smc_hrz_iceI.hh smc_hrz_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -I. -o $@ smc_hrz_ice.cc

smc_hrz_ice.hh smc_hrz_ice.cc smc_hrz_iceI.hh smc_hrz_iceI.cc:	smc_hrz_ice.ice
	$(RM) smc_hrz_ice.hh smc_hrz_ice.cc smc_hrz_iceI.hh smc_hrz_iceI.cc
	$(ICE_ROOT)/bin/slice2cpp --header-ext hh --source-ext cc --impl-c++11 $<

smc_hrz_ice_ice.py:	smc_hrz_ice.ice
	$(RM) smc_hrz_ice_ice.py
	$(ICE_ROOT)/bin/slice2py $<

etn_pdu_ice_server:	etn_pdu_ice_server.o etn_pdu_ice.o signal_exception.o
	$(LINK.cc) -o $@ etn_pdu_ice_server.o etn_pdu_ice.o signal_exception.o \
		-L$(BOOST_LIB) -Xlinker -rpath -Xlinker $(BOOST_LIB) -lboost_thread -lboost_system \
		-L$(ICE_LIB) -Xlinker -rpath -Xlinker $(ICE_LIB) -lIce++11

etn_pdu_ice_server.o:	etn_pdu_ice_server.cc etn_pdu_ice.hh etn_pdu_ice.cc etn_pdu_iceI.hh etn_pdu_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -o $@ etn_pdu_ice_server.cc

etn_pdu_ice_client:	etn_pdu_ice_client.o etn_pdu_ice.o signal_exception.o
	$(LINK.cc) -o $@ etn_pdu_ice_client.o etn_pdu_ice.o signal_exception.o \
		-L$(ICE_LIB) -Xlinker -rpath -Xlinker $(ICE_LIB) -lIce++11

etn_pdu_ice_client.o:	etn_pdu_ice_client.cc etn_pdu_ice.hh etn_pdu_ice.cc etn_pdu_iceI.hh etn_pdu_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -o $@ etn_pdu_ice_client.cc

etn_pdu_ice.o:	etn_pdu_ice.hh etn_pdu_ice.cc etn_pdu_iceI.hh etn_pdu_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -I. -o $@ etn_pdu_ice.cc

etn_pdu_ice.hh etn_pdu_ice.cc etn_pdu_iceI.hh etn_pdu_iceI.cc:	etn_pdu_ice.ice
	$(RM) etn_pdu_ice.hh etn_pdu_ice.cc etn_pdu_iceI.hh etn_pdu_iceI.cc
	$(ICE_ROOT)/bin/slice2cpp --header-ext hh --source-ext cc --impl-c++11 $<

etn_pdu_ice_ice.py:	etn_pdu_ice.ice
	$(RM) etn_pdu_ice_ice.py
	$(ICE_ROOT)/bin/slice2py $<

closed_loop_ice_client:	closed_loop_ice_client.o pid_controller.o smc_hrz_ice.o keys_scpi_ice.o signal_exception.o
	$(LINK.cc) -o $@ closed_loop_ice_client.o pid_controller.o smc_hrz_ice.o keys_scpi_ice.o signal_exception.o \
		-L$(ICE_LIB) -Xlinker -rpath -Xlinker $(ICE_LIB) -lIce++11

closed_loop_ice_client.o:	closed_loop_ice_client.cc smc_hrz_ice.hh smc_hrz_ice.cc smc_hrz_iceI.hh smc_hrz_iceI.cc keys_scpi_ice.hh keys_scpi_ice.cc keys_scpi_iceI.hh keys_scpi_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -o $@ closed_loop_ice_client.cc

### rpclib/msgpack-rpc

keys_scpi_rpclib_server:	keys_scpi_rpclib_server.o signal_exception.o
	$(LINK.cc) -o $@ keys_scpi_rpclib_server.o signal_exception.o \
		-L$(BOOST_LIB) -Xlinker -rpath -Xlinker $(BOOST_LIB) -lboost_thread -lboost_system \
		-L$(RPCLIB_LIB) -lrpc

keys_scpi_rpclib_client:	keys_scpi_rpclib_client.o
	$(LINK.cc) -o $@ keys_scpi_rpclib_client.o \
		-L$(RPCLIB_LIB) -lrpc

smc_hrs_rpclib_server0:	smc_hrs_rpclib_server0.o smc_modbus.o signal_exception.o
	$(LINK.cc) -o $@ smc_hrs_rpclib_server0.o smc_modbus.o signal_exception.o \
		-L$(BOOST_LIB) -Xlinker -rpath -Xlinker $(BOOST_LIB) -lboost_thread -lboost_system \
		-L$(RPCLIB_LIB) -lrpc

smc_hrs_rpclib_server:	smc_hrs_rpclib_server.o smc_modbus.o signal_exception.o
	$(LINK.cc) -o $@ smc_hrs_rpclib_server.o smc_modbus.o signal_exception.o \
		-L$(BOOST_LIB) -Xlinker -rpath -Xlinker $(BOOST_LIB) -lboost_thread -lboost_system \
		-L$(RPCLIB_LIB) -lrpc

smc_hrs_rpclib_client:	smc_hrs_rpclib_client.o signal_exception.o
	$(LINK.cc) -o $@ smc_hrs_rpclib_client.o signal_exception.o \
		-L$(RPCLIB_LIB) -lrpc

smc_hrz_rpclib_server:	smc_hrz_rpclib_server.o smc_modbus.o signal_exception.o
	$(LINK.cc) -o $@ smc_hrz_rpclib_server.o smc_modbus.o signal_exception.o \
		-L$(BOOST_LIB) -Xlinker -rpath -Xlinker $(BOOST_LIB) -lboost_thread -lboost_system \
		-L$(RPCLIB_LIB) -lrpc

smc_hrz_rpclib_client:	smc_hrz_rpclib_client.o signal_exception.o
	$(LINK.cc) -o $@ smc_hrz_rpclib_client.o signal_exception.o \
		-L$(RPCLIB_LIB) -lrpc

smc_2hrz_rpclib_client:	smc_2hrz_rpclib_client.o signal_exception.o
	$(LINK.cc) -o $@ smc_2hrz_rpclib_client.o signal_exception.o \
		-L$(RPCLIB_LIB) -lrpc

etn_pdu_rpclib_server:	etn_pdu_rpclib_server.o signal_exception.o
	$(LINK.cc) -o $@ etn_pdu_rpclib_server.o signal_exception.o \
		-L$(BOOST_LIB) -Xlinker -rpath -Xlinker $(BOOST_LIB) -lboost_thread -lboost_system \
		-L$(RPCLIB_LIB) -lrpc

etn_pdu_rpclib_client:	etn_pdu_rpclib_client.o
	$(LINK.cc) -o $@ etn_pdu_rpclib_client.o \
		-L$(RPCLIB_LIB) -lrpc

### pybind11 (default)

keys_34972a_34901a_ipc.so:	keys_34972a_34901a_ipc_py.o
	$(LINK.cc) -shared -o $@ keys_34972a_34901a_ipc_py.o \
		-L$(PYTHON_LIB) -Xlinker -rpath -Xlinker $(PYTHON_LIB) -lpython3.7m -lrt

keys_34972a_34901a_ipc_py.o:	keys_34972a_34901a_ipc_py.cc keys_34972a_34901a_ipc.hh keys_34972a_34901a_ipc.icc
	$(COMPILE.cc) -DPYTHON_BINDING -o $@ keys_34972a_34901a_ipc_py.cc

smc_modbus.so:	smc_modbus_py.o smc_modbus.o
	$(LINK.cc) -shared -o $@ smc_modbus_py.o smc_modbus.o \
		-L$(PYTHON_LIB) -Xlinker -rpath -Xlinker $(PYTHON_LIB) -lpython3.7m

smc_modbus_py.o:	smc_modbus_py.cc smc_modbus.hh smc_modbus.icc smc_modbus.cc
	$(COMPILE.cc) -o $@ smc_modbus_py.cc

smc_hrs.so:	smc_hrs_py.o smc_modbus.o
	$(LINK.cc) -shared -o $@ smc_hrs_py.o smc_modbus.o \
		-L$(PYTHON_LIB) -Xlinker -rpath -Xlinker $(PYTHON_LIB) -lpython3.7m

smc_hrs_py.o:	smc_hrs_py.cc smc_hrs.hh smc_hrs.icc
	$(COMPILE.cc) -o $@ smc_hrs_py.cc

smc_hrz.so:	smc_hrz_py.o smc_modbus.o
	$(LINK.cc) -shared -o $@ smc_hrz_py.o smc_modbus.o \
		-L$(PYTHON_LIB) -Xlinker -rpath -Xlinker $(PYTHON_LIB) -lpython3.7m

smc_hrz_py.o:	smc_hrz_py.cc smc_hrz.hh smc_hrz.icc
	$(COMPILE.cc) -o $@ smc_hrz_py.cc

smc_hrz_ipc.so:	smc_hrz_ipc_py.o
	$(LINK.cc) -shared -o $@ smc_hrz_ipc_py.o \
		-L$(PYTHON_LIB) -Xlinker -rpath -Xlinker $(PYTHON_LIB) -lpython3.7m -lrt

smc_hrz_ipc_py.o:	smc_hrz_ipc_py.cc smc_hrz_ipc.hh smc_hrz_ipc.icc
	$(COMPILE.cc) -DPYTHON_BINDING -o $@ smc_hrz_ipc_py.cc

scr_tcs1_ipc.so:	scr_tcs1_ipc_py.o
	$(LINK.cc) -shared -o $@ scr_tcs1_ipc_py.o \
		-L$(PYTHON_LIB) -Xlinker -rpath -Xlinker $(PYTHON_LIB) -lpython3.7m -lrt

scr_tcs1_ipc_py.o:	scr_tcs1_ipc_py.cc scr_tcs1_ipc.hh scr_tcs1_ipc.icc
	$(COMPILE.cc) -DPYTHON_BINDING -o $@ scr_tcs1_ipc_py.cc

scr_tcs_ipc.so:	scr_tcs_ipc_py.o
	$(LINK.cc) -shared -o $@ scr_tcs_ipc_py.o \
		-L$(PYTHON_LIB) -Xlinker -rpath -Xlinker $(PYTHON_LIB) -lpython3.7m -lrt

scr_tcs_ipc_py.o:	scr_tcs_ipc_py.cc scr_tcs_ipc.hh scr_tcs_ipc.icc
	$(COMPILE.cc) -DPYTHON_BINDING -o $@ scr_tcs_ipc_py.cc

etn_pdu_ipc.so:	etn_pdu_ipc_py.o
	$(LINK.cc) -shared -o $@ etn_pdu_ipc_py.o \
		-L$(PYTHON_LIB) -Xlinker -rpath -Xlinker $(PYTHON_LIB) -lpython3.7m -lrt

etn_pdu_ipc_py.o:	etn_pdu_ipc_py.cc etn_pdu_ipc.hh etn_pdu_ipc.icc
	$(COMPILE.cc) -DPYTHON_BINDING -o $@ etn_pdu_ipc_py.cc

mhs_enu_ipc.so:	mhs_enu_ipc_py.o
	$(LINK.cc) -shared -o $@ mhs_enu_ipc_py.o \
		-L$(PYTHON_LIB) -Xlinker -rpath -Xlinker $(PYTHON_LIB) -lpython3.7m -lrt

mhs_enu_ipc_py.o:	mhs_enu_ipc_py.cc mhs_enu_ipc.hh mhs_enu_ipc.icc
	$(COMPILE.cc) -DPYTHON_BINDING -o $@ mhs_enu_ipc_py.cc

std_array.so:	std_array_py.o
	$(LINK.cc) -shared -o $@ std_array_py.o \
		-L$(PYTHON_LIB) -Xlinker -rpath -Xlinker $(PYTHON_LIB) -lpython3.7m -lrt

std_array_py.o:	std_array_py.cc
	$(COMPILE.cc) -DPYTHON_BINDING -o $@ std_array_py.cc

std_ctime.so:	std_ctime_py.o
	$(LINK.cc) -shared -o $@ std_ctime_py.o \
		-L$(PYTHON_LIB) -Xlinker -rpath -Xlinker $(PYTHON_LIB) -lpython3.7m -lrt

std_ctime_py.o:	std_ctime_py.cc
	$(COMPILE.cc) -DPYTHON_BINDING -o $@ std_ctime_py.cc

### Boost.Python (legacy)

smc_modbus_boost.so:	smc_modbus_boost_py.o smc_modbus.o
	$(LINK.cc) -shared -o $@ smc_modbus_boost_py.o smc_modbus.o \
		-L$(PYTHON_LIB) -Xlinker -rpath -Xlinker $(PYTHON_LIB) -lpython3.7m \
		-L$(BOOST_LIB) -Xlinker -rpath -Xlinker $(BOOST_LIB) -lboost_python36

smc_modbus_boost_py.o:	smc_modbus_boost_py.cc smc_modbus.hh smc_modbus.icc smc_modbus.cc
	$(COMPILE.cc) -o $@ smc_modbus_boost_py.cc

smc_hrs_boost.so:	smc_hrs_boost_py.o smc_modbus.o
	$(LINK.cc) -shared -o $@ smc_hrs_boost_py.o smc_modbus.o \
		-L$(PYTHON_LIB) -Xlinker -rpath -Xlinker $(PYTHON_LIB) -lpython3.7m \
		-L$(BOOST_LIB) -Xlinker -rpath -Xlinker $(BOOST_LIB) -lboost_python36

smc_hrs_boost_py.o:	smc_hrs_boost_py.cc boost_python_type_converter.hh boost_python_type_converter.icc smc_hrs.hh smc_hrs.icc
	$(COMPILE.cc) -o $@ smc_hrs_boost_py.cc

smc_hrz_boost.so:	smc_hrz_boost_py.o smc_modbus.o
	$(LINK.cc) -shared -o $@ smc_hrz_boost_py.o smc_modbus.o \
		-L$(PYTHON_LIB) -Xlinker -rpath -Xlinker $(PYTHON_LIB) -lpython3.7m \
		-L$(BOOST_LIB) -Xlinker -rpath -Xlinker $(BOOST_LIB) -lboost_python36

smc_hrz_boost_py.o:	smc_hrz_boost_py.cc boost_python_type_converter.hh boost_python_type_converter.icc smc_hrz.hh smc_hrz.icc
	$(COMPILE.cc) -o $@ smc_hrz_boost_py.cc

# DO NOT DELETE
