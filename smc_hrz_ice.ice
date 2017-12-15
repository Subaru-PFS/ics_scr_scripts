[["underscore"]]
module SMC
{
  sequence<short> short_sequence;
  interface HRZThermoChillerIce
  {
    ["cpp:const"]
    short discharge_temperature();
    ["cpp:const"]
    short discharge_flow_rate();
    ["cpp:const"]
    short discharge_pressure();
    ["cpp:const"]
    short status_flag();
    ["cpp:const"]
    short alarm_flag_1();
    ["cpp:const"]
    short alarm_flag_2();
    ["cpp:const"]
    short set_temperature_getter();
    void set_temperature_setter(short temperature);
    ["cpp:const"]
    short set_flow_rate_getter();
    void set_flow_rate_setter(short flow_rate);
    ["cpp:const"]
    bool run_state();
    void run_start();
    void run_stop();
    ["cpp:const"]
    short_sequence read_registers(short address, short quantity);
  }
}
