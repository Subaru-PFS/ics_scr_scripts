CC = cc
CPPFLAGS = -I.. -I/usr/include/python2.7 -I$(PYBIND11_INCLUDE) -I$(BOOST_INCLUDE) -DBOOST_NO_AUTO_PTR -DNDEBUG
CFLAGS = -pedantic -O3 -fPIC -pthread -Wall -Wextra
CXX = c++
CXXFLAGS = -pedantic -std=c++17 -O3 -fPIC -pthread -Wall -Wextra
LDFLAGS =

COMPILE.cc = $(CXX) $(CXXFLAGS) $(CPPFLAGS) -c
LINK.cc = $(CXX) $(CXXFLAGS) $(LDFLAGS)

%.o:	%.cc
	$(COMPILE.cc) -o $@ $<

TARGETS = keys_34972a_34901a_ipc.so smc_hrz_ipc.so scr_tcs_ipc.so etn_pdu_ipc.so

GENERATED_FILES =

GENERATED_DIRECTORIES = __pycache__ SMC KEYS ETN

PYBIND11_ROOT = $(HOME)/src/pybind11
PYBIND11_INCLUDE = $(PYBIND11_ROOT)/include

BOOST_ROOT = /opt/boost/1.66.0+python2.7
BOOST_INCLUDE = $(BOOST_ROOT)/include
BOOST_LIB = $(BOOST_ROOT)/lib

all:	$(TARGETS)

distclean:	clean
	$(RM) -r $(GENERATED_DIRECTORIES)
	$(RM) $(TARGETS)

clean:
	$(RM) *.o $(GENERATED_FILES) *~

### pybind11 (default)

keys_34972a_34901a_ipc.so:	keys_34972a_34901a_ipc_py.o
	$(LINK.cc) -shared -o $@ keys_34972a_34901a_ipc_py.o \
		-lpython2.7 -lrt

keys_34972a_34901a_ipc_py.o:	../keys_34972a_34901a_ipc_py.cc ../keys_34972a_34901a_ipc.hh ../keys_34972a_34901a_ipc.icc
	$(COMPILE.cc) -DPYTHON_BINDING -o $@ ../keys_34972a_34901a_ipc_py.cc

smc_modbus.so:	smc_modbus_py.o smc_modbus.o
	$(LINK.cc) -shared -o $@ smc_modbus_py.o smc_modbus.o \
		-lpython2.7

smc_modbus_py.o:	../smc_modbus_py.cc ../smc_modbus.hh ../smc_modbus.icc ../smc_modbus.cc
	$(COMPILE.cc) -o $@ ../smc_modbus_py.cc

smc_hrs.so:	smc_hrs_py.o smc_modbus.o
	$(LINK.cc) -shared -o $@ smc_hrs_py.o smc_modbus.o \
		-lpython2.7

smc_hrs_py.o:	../smc_hrs_py.cc ../smc_hrs.hh ../smc_hrs.icc
	$(COMPILE.cc) -o $@ ../smc_hrs_py.cc

smc_hrz.so:	smc_hrz_py.o smc_modbus.o
	$(LINK.cc) -shared -o $@ smc_hrz_py.o smc_modbus.o \
		-lpython2.7

smc_hrz_py.o:	../smc_hrz_py.cc ../smc_hrz.hh ../smc_hrz.icc
	$(COMPILE.cc) -o $@ ../smc_hrz_py.cc

smc_hrz_ipc.so:	smc_hrz_ipc_py.o
	$(LINK.cc) -shared -o $@ smc_hrz_ipc_py.o \
		-lpython2.7 -lrt

smc_hrz_ipc_py.o:	../smc_hrz_ipc_py.cc ../smc_hrz_ipc.hh ../smc_hrz_ipc.icc
	$(COMPILE.cc) -DPYTHON_BINDING -o $@ ../smc_hrz_ipc_py.cc

scr_tcs_ipc.so:	scr_tcs_ipc_py.o
	$(LINK.cc) -shared -o $@ scr_tcs_ipc_py.o \
		-lpython2.7 -lrt

scr_tcs_ipc_py.o:	../scr_tcs_ipc_py.cc ../scr_tcs_ipc.hh ../scr_tcs_ipc.icc
	$(COMPILE.cc) -DPYTHON_BINDING -o $@ ../scr_tcs_ipc_py.cc

etn_pdu_ipc.so:	etn_pdu_ipc_py.o
	$(LINK.cc) -shared -o $@ etn_pdu_ipc_py.o \
		-lpython2.7 -lrt

etn_pdu_ipc_py.o:	../etn_pdu_ipc_py.cc ../etn_pdu_ipc.hh ../etn_pdu_ipc.icc
	$(COMPILE.cc) -DPYTHON_BINDING -o $@ ../etn_pdu_ipc_py.cc

# DO NOT DELETE
