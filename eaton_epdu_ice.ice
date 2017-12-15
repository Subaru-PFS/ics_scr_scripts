[["underscore"]]
module Eaton
{
  exception Error
  {
    string reason;
  }
  interface EPDU16Ice
  {
    ["cpp:const"]
    bool get_state(int outlet)
      throws Error;
    ["cpp:const"]
    int get_states();
    void turn_on(int outlet)
      throws Error;
    void turn_off(int outlet)
      throws Error;
    void set_state(int outlet, bool state)
      throws Error;
    void set_states(int states);
  }
}
