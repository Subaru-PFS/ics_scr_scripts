try:
    import simplejson as json
except ImportError:
    import json

def _default(self, obj):
    """Monkey-patch JSONEncoder.default to make arbitrary class objects JSON serializable."""

    # try:
    #     return getattr(obj.__class__, '_to_json')(obj)
    # except AttributeError:
    #     pass
    try:
        return _to_json(obj)
    except TypeError:
        pass
    return _default.default(self, obj)

_default.default = json.JSONEncoder.default
json.JSONEncoder.default = _default

try:
    from simplejson import *
except ImportError:
    from json import *

import functools

@functools.singledispatch
def _to_json(obj):

    raise TypeError('Object of type ' + obj.__class__.__name__ + ' is not JSON serializable')

import std_array

@_to_json.register(std_array.array_int16_16)
@_to_json.register(std_array.array_int32_8)
@_to_json.register(std_array.array_int32_16)
@_to_json.register(std_array.array_double_8)
@_to_json.register(std_array.array_double_60)
def _array_to_json(obj):

    return list(obj)

import std_ctime

@_to_json.register(std_ctime.timespec)
def _timespec_to_json(obj):

    return dict(tv_sec=obj.tv_sec, tv_nsec=obj.tv_nsec)

import etn_pdu_ipc

@_to_json.register(etn_pdu_ipc.PDUData)
def _pdudata_to_json(obj):

    return dict(timestamp=obj.timestamp, states=obj.states)

import keys_34972a_34901a_ipc

@_to_json.register(keys_34972a_34901a_ipc.DAQData)
def _daqdata_to_json(obj):

    return dict(timestamp=obj.timestamp, readings=obj.readings)

import mhs_enu_ipc

@_to_json.register(mhs_enu_ipc.ENUData)
def _enudata_to_json(obj):

    return dict(timestamp=obj.timestamp, temps=obj.temps)

import scr_tms_ipc

@_to_json.register(scr_tms_ipc.TMSData)
def _tmsdata_to_json(obj):

    return dict(timestamp=obj.timestamp, process_temperature=obj.process_temperature, temperature_weights=obj.temperature_weights)

import scr_tcs_ipc

@_to_json.register(scr_tcs_ipc.TCSData)
def _tcsdata_to_json(obj):

    return dict(
        timestamp=obj.timestamp,
        process_value=obj.process_value,
        setpoint_value=obj.setpoint_value,
        offset_value=obj.offset_value,
        control_value=obj.control_value,
        proportional_gain=obj.proportional_gain,
        integral_gain=obj.integral_gain,
        derivative_gain=obj.derivative_gain,
        integral_limit=obj.integral_limit,
        back_calculation_gain=obj.back_calculation_gain,
        control_limit=obj.control_limit,
        control_hysteresis=obj.control_hysteresis,
        sampling_interval=obj.sampling_interval,
        system_state=obj.system_state
    )

import smc_hrz_ipc

@_to_json.register(smc_hrz_ipc.HRZData)
def _hrzdata_to_json(obj):

    return dict(timestamp=obj.timestamp, registers=obj.registers)
