#ifndef LOGGER_HH_
#define LOGGER_HH_

#include <memory>
#include <string>
//#define SPDLOG_FMT_PRINTF
#include "spdlog/spdlog.h"

namespace Logger
{

namespace Level
{

constexpr spdlog::level::level_enum TRACE = spdlog::level::trace;
constexpr spdlog::level::level_enum DEBUG = spdlog::level::debug;
constexpr spdlog::level::level_enum INFO = spdlog::level::info;
constexpr spdlog::level::level_enum WARNING = spdlog::level::warn;
constexpr spdlog::level::level_enum ERROR = spdlog::level::err;
constexpr spdlog::level::level_enum CRITICAL = spdlog::level::critical;

}       // namespace Level

using Logger = spdlog::logger;
    
std::shared_ptr<Logger> get_logger(const std::string& logger_name, const std::string& file_name);

}       // namespace Logger

#include "logger.icc"

#endif  // !LOGGER_HH_
