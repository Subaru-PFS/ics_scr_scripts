#ifndef PID_CONTROLLER_HH_
#define PID_CONTROLLER_HH_

#include <ctime>
#include "boost/circular_buffer.hpp"

class PIDController
{
public:
    PIDController();
    //PIDController(const PIDController&);
    //PIDController& operator=(const PIDController&);
    //~PIDController();
    void process_value(double value, const struct ::timespec& sample_time);
    void process_value(double value);
    void integral_tracking(double control_value, double process_value);
    void sleep(std::time_t value);
    // Setters
    void setpoint_value(double value);
    void offset_value(double value);
    void proportional_gain(double value);
    void integral_gain(double value);
    void derivative_gain(double value);
    void integral_limit(double value);
    void control_lower_limit(double value);
    void control_upper_limit(double value);
    void error_deadband(double value);
    void error_transition_band(double value);
    // Getters
    double setpoint_value() const;
    double offset_value() const;
    double control_value() const;
    double proportional_gain() const;
    double integral_gain() const;
    double derivative_gain() const;
    double integral_limit() const;
    double control_lower_limit() const;
    double control_upper_limit() const;
    double error_deadband() const;
    double error_transition_band() const;
    double integral_term() const;
private:
    double setpoint_value_;
    double offset_value_;
    double control_value_;
    double proportional_gain_;
    double integral_gain_;
    double derivative_gain_;
    double integral_limit_;
    double control_lower_limit_;
    double control_upper_limit_;
    double error_deadband_;
    double error_transition_band_;
    double integral_term_;
    boost::circular_buffer<struct ::timespec> sample_time_;
    boost::circular_buffer<double> process_value_;
    boost::circular_buffer<double> error_;
};

#include "pid_controller.icc"

#endif  // !PID_CONTROLLER_HH_
