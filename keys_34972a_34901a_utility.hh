#ifndef KEYS_34972A_34901A_UTILITY_HH_
#define KEYS_34972A_34901A_UTILITY_HH_

#include <vector>
#include <cstddef>
#include "keys_34972a_utility.hh"

namespace KEYS
{

std::size_t to_index(std::size_t x);
std::size_t to_channel(std::size_t x);
std::vector<std::size_t> to_index(std::vector<std::size_t> /* copy */ v);
std::vector<std::size_t> to_channel(std::vector<std::size_t> /* copy */ v);
void to_index_inplace(std::vector<std::size_t>& v);
void to_channel_inplace(std::vector<std::size_t>& v);
    
}       // namespace KEYS

#include "keys_34972a_34901a_utility.icc"

#endif  // !KEYS_34972A_34901A_UTILITY_HH_
