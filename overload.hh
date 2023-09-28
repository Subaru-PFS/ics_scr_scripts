#ifndef EXT_OVERLOAD_HH_
#define EXT_OVERLOAD_HH_

namespace ext
{
#if 0
}
#endif

template <typename... Ts>
struct overload
    : Ts...
{
    using Ts::operator()...;
};

#if __cplusplus < 202002L

// not required as of c++20
template <typename... Ts> overload(Ts...) -> overload<Ts...>;

#endif  // __cplusplus < 202002L

}       // namespace ext

#endif  // !EXT_OVERLOAD_HH_
