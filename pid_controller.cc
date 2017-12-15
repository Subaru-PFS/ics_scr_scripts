#include <algorithm>
#include <iostream>
#include <ctime>
#include "pid_controller.hh"

void
PIDController::process_value(double value, const struct ::timespec& sample_time)
{
    sample_time_.push_front(sample_time);
    process_value_.push_front(value);
    error_.push_front(setpoint_value_ - process_value_[0]);
    const double proportional = proportional_gain_ * error_[0];
    double sampling_interval, derivative;
    if (sample_time_.size() > 1)
    {
        sampling_interval = (sample_time_[0].tv_sec - sample_time_[1].tv_sec)
            + 1e-9 * (sample_time_[0].tv_nsec - sample_time_[1].tv_nsec);
        integral_ = std::max(- integral_limit_, std::min(integral_ + integral_gain_ * (error_[0] * sampling_interval), integral_limit_));
        derivative = derivative_gain_ * (error_[0] - error_[1]) / sampling_interval;
    }
    else
    {
        sampling_interval = 0.0;
        integral_ = 0.0;
        derivative = 0.0;
    }
    const double unsaturated_control_value = setpoint_value_ + offset_value_ + proportional + integral_ + derivative;
    control_value_ = std::max(setpoint_value_ - control_limit_, std::min(unsaturated_control_value, setpoint_value_ + control_limit_));
    // back-calculation
    integral_ += back_calculation_gain_ * (control_value_ - unsaturated_control_value);
    
    std::cerr << "process_value = " << process_value_[0] << std::endl;
    std::cerr << "setpoint_value = " << setpoint_value_ << std::endl;
    std::cerr << "error = " << error_[0] << std::endl;
    std::cerr << "sampling_interval = " << sampling_interval << std::endl;
    std::cerr << "proportional_term = " << proportional << std::endl;
    std::cerr << "integral_term = " << integral_ << std::endl;
    std::cerr << "derivative_term = " << derivative << std::endl;
    std::cerr << "offset_value = " << offset_value_ << std::endl;
    std::cerr << "unsaturated_control_value = " << unsaturated_control_value << std::endl;
    std::cerr << "control_value = " << control_value_ << std::endl;
}

void
PIDController::process_value(double value)
{
    struct ::timespec sample_time;
    ::clock_gettime(CLOCK_REALTIME, &sample_time);
    process_value(value, sample_time);
}

void
PIDController::setpoint_value(double value)
{
    setpoint_value_ = value;
    integral_ = 0.0;
}
