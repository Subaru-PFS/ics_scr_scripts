[["underscore"]]
module Keysight
{
  sequence<double> double_sequence;
  interface SCPIIce
  {
    ["cpp:const"]
    double_sequence read();
  }
}
