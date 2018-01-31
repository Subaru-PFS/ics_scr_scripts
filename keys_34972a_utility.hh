#ifndef KEYS_34972A_UTILITY_HH_
#define KEYS_34972A_UTILITY_HH_

#include <string>
#include <vector>
#include <cstddef>
#include "keys_scpi.hh"

namespace KEYS
{

void initialize_from_file(SCPI& scpi, const std::string& file);
void set_scan_list(SCPI& scpi, const std::vector<std::size_t>& v);
std::vector<std::size_t> get_scan_list(SCPI& scpi);
std::size_t get_scan_size(SCPI& scpi);
std::string stringify_scan_list(const std::vector<std::size_t>& v, bool definite = false);
std::vector<std::size_t> unstringify_scan_list(const std::string& s);

}       // namespace KEYS

#include "keys_34972a_utility.icc"

#endif  // !KEYS_34972A_UTILITY_HH_
