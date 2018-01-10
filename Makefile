CC = cc
CPPFLAGS = -I/usr/include/python3.5 -I$(PYBIND11_INCLUDE) -I$(SPDLOG_INCLUDE) -I$(BOOST_INCLUDE) -I$(ICE_INCLUDE) -I$(RPCLIB_INCLUDE) -DNDEBUG
CFLAGS = -pedantic -O3 -fPIC -pthread -Wall -Wextra
CXX = c++
CXXFLAGS = -pedantic -std=c++17 -O3 -fPIC -pthread -Wall -Wextra
LDFLAGS =

COMPILE.cc = $(CXX) $(CXXFLAGS) $(CPPFLAGS) -c
LINK.cc = $(CXX) $(CXXFLAGS) $(LDFLAGS)

%.o:	%.cc
	$(COMPILE.cc) -o $@ $<

TARGETS = keysight_scpi_tester keysight_alarm_tester keysight_34972a_34901a_tester keysight_34972a_34901a_simulator smc_modbus_tester smc_hrs_tester smc_hrz_tester closed_loop_tester open_loop_logger step_response_logger digi_client_tester smc_modbus.so smc_hrs.so smc_hrz.so smc_modbus_boost.so smc_hrs_boost.so smc_hrz_boost.so smc_hrz_simulator eaton_pdu_tester eaton_pdu_simulator aa_actuated_valve_tester aa_actuated_valve_simulator scr_simulator $(IPC_TARGETS) $(ICE_TARGETS) $(RPCLIB_TARGETS)

IPC_TARGETS = keysight_34972a_34901a_ipc_server keysight_34972a_34901a_ipc_client keysight_34972a_34901a_ipc.so smc_hrz_ipc_server smc_hrz_ipc_client smc_hrz_ipc.so smc_ccs_ipc_server smc_ccs_ipc.so eaton_pdu_ipc_server eaton_pdu_ipc_client eaton_pdu_ipc.so aa_actuated_valve_ipc_overlay_tester ipc_resource_allocator ipc_resource_remover ipc_resource_printer

ICE_TARGETS = keysight_scpi_ice_server keysight_scpi_ice_client keysight_scpi_ice_ice.py smc_hrs_ice_server smc_hrs_ice_client smc_hrs_ice_ice.py smc_hrz_ice_server smc_hrz_ice_client smc_hrz_ice_ice.py eaton_pdu_ice_server eaton_pdu_ice_client eaton_pdu_ice_ice.py closed_loop_ice_client

RPCLIB_TARGETS = keysight_scpi_rpclib_server keysight_scpi_rpclib_client smc_hrs_rpclib_server0 smc_hrs_rpclib_server smc_hrs_rpclib_client smc_hrz_rpclib_server smc_hrz_rpclib_client smc_2hrz_rpclib_client eaton_pdu_rpclib_server eaton_pdu_rpclib_client

GENERATED_FILES = keysight_scpi_ice.hh keysight_scpi_ice.cc keysight_scpi_iceI.hh keysight_scpi_iceI.cc keysight_scpi_ice_ice.py smc_hrs_ice.hh smc_hrs_ice.cc smc_hrs_iceI.hh smc_hrs_iceI.cc smc_hrs_ice_ice.py smc_hrz_ice.hh smc_hrz_ice.cc smc_hrz_iceI.hh smc_hrz_iceI.cc smc_hrz_ice_ice.py eaton_pdu_ice.hh eaton_pdu_ice.cc eaton_pdu_iceI.hh eaton_pdu_iceI.cc eaton_pdu_ice_ice.py

GENERATED_DIRECTORIES = __pycache__ SMC KEYS ETN

PYBIND11_ROOT = $(HOME)/src/pybind11
PYBIND11_INCLUDE = $(PYBIND11_ROOT)/include

SPDLOG_ROOT = $(HOME)/src/spdlog
SPDLOG_INCLUDE = $(SPDLOG_ROOT)/include

BOOST_ROOT = /opt/boost/1.66.0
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

keysight_scpi_tester:	keysight_scpi_tester.o signal_exception.o
	$(LINK.cc) -o $@ keysight_scpi_tester.o signal_exception.o

keysight_alarm_tester:	keysight_alarm_tester.o signal_exception.o
	$(LINK.cc) -o $@ keysight_alarm_tester.o signal_exception.o

keysight_34972a_34901a_tester:	keysight_34972a_34901a_tester.o signal_exception.o
	$(LINK.cc) -o $@ keysight_34972a_34901a_tester.o signal_exception.o

smc_modbus_tester:	smc_modbus_tester.o smc_modbus.o signal_exception.o
	$(LINK.cc) -o $@ smc_modbus_tester.o smc_modbus.o signal_exception.o

smc_hrs_tester:	smc_hrs_tester.o smc_modbus.o signal_exception.o
	$(LINK.cc) -o $@ smc_hrs_tester.o smc_modbus.o signal_exception.o

smc_hrz_tester:	smc_hrz_tester.o smc_modbus.o signal_exception.o
	$(LINK.cc) -o $@ smc_hrz_tester.o smc_modbus.o signal_exception.o

digi_client_tester:	digi_client_tester.o smc_modbus.o signal_exception.o
	$(LINK.cc) -o $@ digi_client_tester.o smc_modbus.o signal_exception.o

eaton_pdu_tester:	eaton_pdu_tester.o
	$(LINK.cc) -o $@ eaton_pdu_tester.o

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

keysight_34972a_34901a_simulator:	keysight_34972a_34901a_simulator.o signal_exception.o
	$(LINK.cc) -o $@ keysight_34972a_34901a_simulator.o signal_exception.o -lrt

smc_hrz_simulator:	smc_hrz_simulator.o smc_modbus_master.o signal_exception.o
	$(LINK.cc) -o $@ smc_hrz_simulator.o smc_modbus_master.o signal_exception.o -lrt

aa_actuated_valve_simulator:	aa_actuated_valve_simulator.o signal_exception.o
	$(LINK.cc) -o $@ aa_actuated_valve_simulator.o signal_exception.o -lrt

eaton_pdu_simulator:	eaton_pdu_simulator.o signal_exception.o
	$(LINK.cc) -o $@ eaton_pdu_simulator.o signal_exception.o -lrt

scr_simulator:	scr_simulator.o signal_exception.o
	$(LINK.cc) -o $@ scr_simulator.o signal_exception.o -lrt

### Boost IPC

keysight_34972a_34901a_ipc_server:	keysight_34972a_34901a_ipc_server.o signal_exception.o
	$(LINK.cc) -o $@ keysight_34972a_34901a_ipc_server.o signal_exception.o -lrt

keysight_34972a_34901a_ipc_client:	keysight_34972a_34901a_ipc_client.o signal_exception.o
	$(LINK.cc) -o $@ keysight_34972a_34901a_ipc_client.o signal_exception.o -lrt

smc_hrz_ipc_server:	smc_hrz_ipc_server.o smc_modbus.o signal_exception.o
	$(LINK.cc) -o $@ smc_hrz_ipc_server.o smc_modbus.o signal_exception.o -lrt

smc_hrz_ipc_client:	smc_hrz_ipc_client.o signal_exception.o
	$(LINK.cc) -o $@ smc_hrz_ipc_client.o signal_exception.o -lrt

smc_ccs_ipc_server:	smc_ccs_ipc_server.o pid_controller.o signal_exception.o
	$(LINK.cc) -o $@ smc_ccs_ipc_server.o pid_controller.o signal_exception.o -lrt

eaton_pdu_ipc_server:	eaton_pdu_ipc_server.o signal_exception.o
	$(LINK.cc) -o $@ eaton_pdu_ipc_server.o signal_exception.o -lrt

eaton_pdu_ipc_client:	eaton_pdu_ipc_client.o signal_exception.o
	$(LINK.cc) -o $@ eaton_pdu_ipc_client.o signal_exception.o -lrt

aa_actuated_valve_ipc_overlay_tester:	aa_actuated_valve_ipc_overlay_tester.o
	$(LINK.cc) -o $@ aa_actuated_valve_ipc_overlay_tester.o -lrt

ipc_resource_allocator:	ipc_resource_allocator.o
	$(LINK.cc) -o $@ ipc_resource_allocator.o -lrt

ipc_resource_remover:	ipc_resource_remover.o
	$(LINK.cc) -o $@ ipc_resource_remover.o -lrt

ipc_resource_printer:	ipc_resource_printer.o
	$(LINK.cc) -o $@ ipc_resource_printer.o -lrt

### ZeroC Ice

keysight_scpi_ice_server:	keysight_scpi_ice_server.o keysight_scpi_ice.o signal_exception.o
	$(LINK.cc) -o $@ keysight_scpi_ice_server.o keysight_scpi_ice.o signal_exception.o \
		-L$(BOOST_LIB) -Xlinker -rpath -Xlinker $(BOOST_LIB) -lboost_thread -lboost_system \
		-L$(ICE_LIB) -Xlinker -rpath -Xlinker $(ICE_LIB) -lIce++11

keysight_scpi_ice_server.o:	keysight_scpi_ice_server.cc keysight_scpi_ice.hh keysight_scpi_ice.cc keysight_scpi_iceI.hh keysight_scpi_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -o $@ keysight_scpi_ice_server.cc

keysight_scpi_ice_client:	keysight_scpi_ice_client.o keysight_scpi_ice.o signal_exception.o
	$(LINK.cc) -o $@ keysight_scpi_ice_client.o keysight_scpi_ice.o signal_exception.o \
		-L$(ICE_LIB) -Xlinker -rpath -Xlinker $(ICE_LIB) -lIce++11

keysight_scpi_ice_client.o:	keysight_scpi_ice_client.cc keysight_scpi_ice.hh keysight_scpi_ice.cc keysight_scpi_iceI.hh keysight_scpi_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -o $@ keysight_scpi_ice_client.cc

keysight_scpi_ice.o:	keysight_scpi_ice.hh keysight_scpi_ice.cc keysight_scpi_iceI.hh keysight_scpi_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -I. -o $@ keysight_scpi_ice.cc

keysight_scpi_ice.hh keysight_scpi_ice.cc keysight_scpi_iceI.hh keysight_scpi_iceI.cc:	keysight_scpi_ice.ice
	$(RM) keysight_scpi_ice.hh keysight_scpi_ice.cc keysight_scpi_iceI.hh keysight_scpi_iceI.cc
	$(ICE_ROOT)/bin/slice2cpp --header-ext hh --source-ext cc --impl-c++11 $<

keysight_scpi_ice_ice.py:	keysight_scpi_ice.ice
	$(RM) keysight_scpi_ice_ice.py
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

eaton_pdu_ice_server:	eaton_pdu_ice_server.o eaton_pdu_ice.o signal_exception.o
	$(LINK.cc) -o $@ eaton_pdu_ice_server.o eaton_pdu_ice.o signal_exception.o \
		-L$(BOOST_LIB) -Xlinker -rpath -Xlinker $(BOOST_LIB) -lboost_thread -lboost_system \
		-L$(ICE_LIB) -Xlinker -rpath -Xlinker $(ICE_LIB) -lIce++11

eaton_pdu_ice_server.o:	eaton_pdu_ice_server.cc eaton_pdu_ice.hh eaton_pdu_ice.cc eaton_pdu_iceI.hh eaton_pdu_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -o $@ eaton_pdu_ice_server.cc

eaton_pdu_ice_client:	eaton_pdu_ice_client.o eaton_pdu_ice.o signal_exception.o
	$(LINK.cc) -o $@ eaton_pdu_ice_client.o eaton_pdu_ice.o signal_exception.o \
		-L$(ICE_LIB) -Xlinker -rpath -Xlinker $(ICE_LIB) -lIce++11

eaton_pdu_ice_client.o:	eaton_pdu_ice_client.cc eaton_pdu_ice.hh eaton_pdu_ice.cc eaton_pdu_iceI.hh eaton_pdu_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -o $@ eaton_pdu_ice_client.cc

eaton_pdu_ice.o:	eaton_pdu_ice.hh eaton_pdu_ice.cc eaton_pdu_iceI.hh eaton_pdu_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -I. -o $@ eaton_pdu_ice.cc

eaton_pdu_ice.hh eaton_pdu_ice.cc eaton_pdu_iceI.hh eaton_pdu_iceI.cc:	eaton_pdu_ice.ice
	$(RM) eaton_pdu_ice.hh eaton_pdu_ice.cc eaton_pdu_iceI.hh eaton_pdu_iceI.cc
	$(ICE_ROOT)/bin/slice2cpp --header-ext hh --source-ext cc --impl-c++11 $<

eaton_pdu_ice_ice.py:	eaton_pdu_ice.ice
	$(RM) eaton_pdu_ice_ice.py
	$(ICE_ROOT)/bin/slice2py $<

closed_loop_ice_client:	closed_loop_ice_client.o pid_controller.o smc_hrz_ice.o keysight_scpi_ice.o signal_exception.o
	$(LINK.cc) -o $@ closed_loop_ice_client.o pid_controller.o smc_hrz_ice.o keysight_scpi_ice.o signal_exception.o \
		-L$(ICE_LIB) -Xlinker -rpath -Xlinker $(ICE_LIB) -lIce++11

closed_loop_ice_client.o:	closed_loop_ice_client.cc smc_hrz_ice.hh smc_hrz_ice.cc smc_hrz_iceI.hh smc_hrz_iceI.cc keysight_scpi_ice.hh keysight_scpi_ice.cc keysight_scpi_iceI.hh keysight_scpi_iceI.cc
	$(COMPILE.cc) -DICE_CPP11_MAPPING -o $@ closed_loop_ice_client.cc

### rpclib/msgpack-rpc

keysight_scpi_rpclib_server:	keysight_scpi_rpclib_server.o signal_exception.o
	$(LINK.cc) -o $@ keysight_scpi_rpclib_server.o signal_exception.o \
		-L$(BOOST_LIB) -Xlinker -rpath -Xlinker $(BOOST_LIB) -lboost_thread -lboost_system \
		-L$(RPCLIB_LIB) -lrpc

keysight_scpi_rpclib_client:	keysight_scpi_rpclib_client.o
	$(LINK.cc) -o $@ keysight_scpi_rpclib_client.o \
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

eaton_pdu_rpclib_server:	eaton_pdu_rpclib_server.o signal_exception.o
	$(LINK.cc) -o $@ eaton_pdu_rpclib_server.o signal_exception.o \
		-L$(BOOST_LIB) -Xlinker -rpath -Xlinker $(BOOST_LIB) -lboost_thread -lboost_system \
		-L$(RPCLIB_LIB) -lrpc

eaton_pdu_rpclib_client:	eaton_pdu_rpclib_client.o
	$(LINK.cc) -o $@ eaton_pdu_rpclib_client.o \
		-L$(RPCLIB_LIB) -lrpc

### pybind11 (default)

keysight_34972a_34901a_ipc.so:	keysight_34972a_34901a_ipc_py.o
	$(LINK.cc) -shared -o $@ keysight_34972a_34901a_ipc_py.o \
		-lpython3.5m -lrt

keysight_34972a_34901a_ipc_py.o:	keysight_34972a_34901a_ipc_py.cc keysight_34972a_34901a_ipc.hh keysight_34972a_34901a_ipc.icc
	$(COMPILE.cc) -DPYTHON_BINDING -o $@ keysight_34972a_34901a_ipc_py.cc

smc_modbus.so:	smc_modbus_py.o smc_modbus.o
	$(LINK.cc) -shared -o $@ smc_modbus_py.o smc_modbus.o \
		-lpython3.5m

smc_modbus_py.o:	smc_modbus_py.cc smc_modbus.hh smc_modbus.icc smc_modbus.cc
	$(COMPILE.cc) -o $@ smc_modbus_py.cc

smc_hrs.so:	smc_hrs_py.o smc_modbus.o
	$(LINK.cc) -shared -o $@ smc_hrs_py.o smc_modbus.o \
		-lpython3.5m

smc_hrs_py.o:	smc_hrs_py.cc smc_hrs.hh smc_hrs.icc
	$(COMPILE.cc) -o $@ smc_hrs_py.cc

smc_hrz.so:	smc_hrz_py.o smc_modbus.o
	$(LINK.cc) -shared -o $@ smc_hrz_py.o smc_modbus.o \
		-lpython3.5m

smc_hrz_py.o:	smc_hrz_py.cc smc_hrz.hh smc_hrz.icc
	$(COMPILE.cc) -o $@ smc_hrz_py.cc

smc_hrz_ipc.so:	smc_hrz_ipc_py.o
	$(LINK.cc) -shared -o $@ smc_hrz_ipc_py.o \
		-lpython3.5m -lrt

smc_hrz_ipc_py.o:	smc_hrz_ipc_py.cc smc_hrz_ipc.hh smc_hrz_ipc.icc
	$(COMPILE.cc) -DPYTHON_BINDING -o $@ smc_hrz_ipc_py.cc

smc_ccs_ipc.so:	smc_ccs_ipc_py.o
	$(LINK.cc) -shared -o $@ smc_ccs_ipc_py.o \
		-lpython3.5m -lrt

smc_ccs_ipc_py.o:	smc_ccs_ipc_py.cc smc_ccs_ipc.hh smc_ccs_ipc.icc
	$(COMPILE.cc) -DPYTHON_BINDING -o $@ smc_ccs_ipc_py.cc

eaton_pdu_ipc.so:	eaton_pdu_ipc_py.o
	$(LINK.cc) -shared -o $@ eaton_pdu_ipc_py.o \
		-lpython3.5m -lrt

eaton_pdu_ipc_py.o:	eaton_pdu_ipc_py.cc eaton_pdu_ipc.hh eaton_pdu_ipc.icc
	$(COMPILE.cc) -DPYTHON_BINDING -o $@ eaton_pdu_ipc_py.cc

### Boost.Python (legacy)

smc_modbus_boost.so:	smc_modbus_boost_py.o smc_modbus.o
	$(LINK.cc) -shared -o $@ smc_modbus_boost_py.o smc_modbus.o \
		-lpython3.5m \
		-L$(BOOST_LIB) -Xlinker -rpath -Xlinker $(BOOST_LIB) -lboost_python3

smc_modbus_boost_py.o:	smc_modbus_boost_py.cc smc_modbus.hh smc_modbus.icc smc_modbus.cc
	$(COMPILE.cc) -o $@ smc_modbus_boost_py.cc

smc_hrs_boost.so:	smc_hrs_boost_py.o smc_modbus.o
	$(LINK.cc) -shared -o $@ smc_hrs_boost_py.o smc_modbus.o \
		-lpython3.5m \
		-L$(BOOST_LIB) -Xlinker -rpath -Xlinker $(BOOST_LIB) -lboost_python3

smc_hrs_boost_py.o:	smc_hrs_boost_py.cc boost_python_type_converter.hh boost_python_type_converter.icc smc_hrs.hh smc_hrs.icc
	$(COMPILE.cc) -o $@ smc_hrs_boost_py.cc

smc_hrz_boost.so:	smc_hrz_boost_py.o smc_modbus.o
	$(LINK.cc) -shared -o $@ smc_hrz_boost_py.o smc_modbus.o \
		-lpython3.5m \
		-L$(BOOST_LIB) -Xlinker -rpath -Xlinker $(BOOST_LIB) -lboost_python3

smc_hrz_boost_py.o:	smc_hrz_boost_py.cc boost_python_type_converter.hh boost_python_type_converter.icc smc_hrz.hh smc_hrz.icc
	$(COMPILE.cc) -o $@ smc_hrz_boost_py.cc

# DO NOT DELETE
