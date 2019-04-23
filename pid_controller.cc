#include <algorithm>
#include <cmath>
#include <ctime>
#include "pid_controller.hh"

void
PIDController::process_value(double value, const struct ::timespec& sample_time)
{
    sample_time_.push_front(sample_time);
    process_value_.push_front(value);
    const double error = setpoint_value_ - process_value_[0];
    error_.push_front(error_deadband_ + error_transition_band_ < std::abs(error) ? error : std::abs(error) <= error_deadband_ ? 0.0 : (error - std::copysign(error_deadband_, error)) * (error_deadband_ + error_transition_band_) / error_transition_band_);
    const double proportional_term = proportional_gain_ * error_[0];
    double sampling_interval = 0.0;
    double derivative_term = 0.0;
    if (sample_time_.size() > 1)
    {
        sampling_interval = (sample_time_[0].tv_sec - sample_time_[1].tv_sec) + 1e-9 * (sample_time_[0].tv_nsec - sample_time_[1].tv_nsec);
        integral_term_ = std::max(- integral_limit_, std::min(integral_term_ + integral_gain_ * 5e-1 * (error_[0] + error_[1]) * sampling_interval, integral_limit_));
        derivative_term = derivative_gain_ * (- process_value_[0] + process_value_[1]) / sampling_interval;
    }
    const double unsaturated_control_output = proportional_term + integral_term_ + derivative_term;
    const double saturated_control_output = std::max(- control_limit_, std::min(unsaturated_control_output, control_limit_));
    control_value_ = setpoint_value_ + offset_value_ + saturated_control_output;
    // back-calculation
    integral_term_ += back_calculation_gain_ * (saturated_control_output - unsaturated_control_output);
}

void
PIDController::process_value(double value)
{
    struct ::timespec sample_time;
    ::clock_gettime(CLOCK_REALTIME, &sample_time);
    process_value(value, sample_time);
}

void
PIDController::integral_tracking(double control_value, double process_value)
{
    if (sample_time_.size() > 0)
    {
        sample_time_.clear();
        process_value_.clear();
        error_.clear();
    }
    const double proportional_term = proportional_gain_ * (setpoint_value_ - process_value);
    integral_term_ = control_value - (setpoint_value_ + offset_value_ + proportional_term);
    const double unsaturated_control_output = proportional_term + integral_term_;
    const double saturated_control_output = std::max(- control_limit_, std::min(unsaturated_control_output, control_limit_));
    control_value_ = setpoint_value_ + offset_value_ + saturated_control_output;
    // back-calculation
    integral_term_ += back_calculation_gain_ * (saturated_control_output - unsaturated_control_output);
}
