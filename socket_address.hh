// 
// Copyright 2017 California Institute of Technology. For questions or
// comments about this software, please contact the author, Hiroshige Yoshida
// at <hyoshida@caltech.edu>.
//
// Permission to use, copy and distribute this software and its documentation
// for academic and/or non-profit research purposes, without fee and without a
// written agreement is hereby granted, provided that the above copyright
// notice, this paragraph and the following three paragraphs appear in all
// copies.
//
// The California Institute of Technology makes no proprietary claims to the
// results, prototypes, or systems supporting and/or necessary for the use of
// the research, results and/or prototypes for academic and/or non-profit
// research uses only. However, to the extent that any software and system
// built in collaboration with industry partners may incorporate proprietary
// designs of the industry partners, it is possible that certain restrictions
// may be imposed on the proprietary information.
//
// In no event shall California Institute of Technology be liable to any party
// for direct, indirect, special, incidental or consequential damages,
// including lost profits, arising out of the use of this software and its
// documentation, even if the California Institute of Technology has been
// advised of the possibility of such damage.
//
// The California Institute of Technology specifically disclaims any
// warranties, including the implied warranties or merchantability and fitness
// for a particular purpose. The software and documentation provided hereunder
// is on an "as is" basis, and the California Institute of Technology has no
// obligations to provide maintenance, support, updates, enhancements or
// modifications.
//

#ifndef NET_SOCKET_ADDRESS_HH_
#define NET_SOCKET_ADDRESS_HH_

#include <sys/types.h>
#include <sys/socket.h>
#include <netinet/in.h>
#include <netdb.h>
#include <sys/un.h>
#include <stdint.h>
#include <cstddef>
#include "socket_exception.hh"

namespace net
{

template<int F, int T, int P>
struct protocol_traits
{
    enum
    {
        family = F,     // Communication domain (PF_INET, etc.)
        type = T,       // Communication semantics (SOCK_STREAM, etc.)
        protocol = P    // A particular protocol to be used (IPPROTO_IP, etc.)
    };
    //typedef struct {} port_t;
    //typedef struct {} addr_t;
    //typedef struct {} sockaddr_t;
    //static port_t& port_of(sockaddr_t& sa);
    //static const port_t& port_of(const sockaddr_t& sa);
    //static addr_t& addr_of(sockaddr_t& sa);
    //static const addr_t& addr_of(const sockaddr_t& sa);
};

template<int T, int P>
struct protocol_traits<PF_INET6, T, P>
{
    enum
    {
        family = PF_INET6,
        type = T,
        protocol = P
    };
    typedef ::uint16_t port_t;
    typedef struct ::in6_addr addr_t;
    typedef struct ::sockaddr_in6 sockaddr_t;
    static port_t& port_of(sockaddr_t& sa) { return sa.sin6_port; }
    static const port_t& port_of(const sockaddr_t& sa) { return sa.sin6_port; }
    static addr_t& addr_of(sockaddr_t& sa) { return sa.sin6_addr; }
    static const addr_t& addr_of(const sockaddr_t& sa) { return sa.sin6_addr; }
};

template<int T, int P>
struct protocol_traits<PF_INET, T, P>
{
    enum
    {
        family = PF_INET,
        type = T,
        protocol = P
    };
    typedef ::uint16_t port_t;
    typedef struct ::in_addr addr_t;
    typedef struct ::sockaddr_in sockaddr_t;
    static port_t& port_of(sockaddr_t& sa) { return sa.sin_port; }
    static const port_t& port_of(const sockaddr_t& sa) { return sa.sin_port; }
    static addr_t& addr_of(sockaddr_t& sa) { return sa.sin_addr; }
    static const addr_t& addr_of(const sockaddr_t& sa) { return sa.sin_addr; }
};

template<int T, int P>
struct protocol_traits<PF_UNIX, T, P>
{
    enum
    {
        family = PF_UNIX,
        type = T,
        protocol = P
    };
    typedef struct ::sockaddr_un sockaddr_t;
};

typedef protocol_traits<PF_INET6, SOCK_STREAM, 0> TCPIPv6;
typedef protocol_traits<PF_INET6, SOCK_DGRAM, 0> UDPIPv6;
typedef protocol_traits<PF_INET, SOCK_STREAM, 0> TCPIPv4;
typedef protocol_traits<PF_INET, SOCK_DGRAM, 0> UDPIPv4;
typedef protocol_traits<PF_UNIX, SOCK_STREAM, 0> UnixSTREAM;
typedef protocol_traits<PF_UNIX, SOCK_DGRAM, 0> UnixDGRAM;

template<int P>
struct protocol_traits<PF_INET6, SOCK_RAW, P>
{
    enum
    {
        family = PF_INET6,
        type = SOCK_RAW,
        protocol = P
    };
    typedef struct ::in6_addr addr_t;
    typedef struct ::sockaddr_in6 sockaddr_t;
    static addr_t& addr_of(sockaddr_t& sa) { return sa.sin6_addr; }
    static const addr_t& addr_of(const sockaddr_t& sa) { return sa.sin6_addr; }
};

template<int P>
struct protocol_traits<PF_INET, SOCK_RAW, P>
{
    enum
    {
        family = PF_INET,
        type = SOCK_RAW,
        protocol = P
    };
    typedef struct ::in_addr addr_t;
    typedef struct ::sockaddr_in sockaddr_t;
    static addr_t& addr_of(sockaddr_t& sa) { return sa.sin_addr; }
    static const addr_t& addr_of(const sockaddr_t& sa) { return sa.sin_addr; }
};

typedef protocol_traits<PF_INET6, SOCK_RAW, IPPROTO_ICMPV6> ICMPv6;
typedef protocol_traits<PF_INET, SOCK_RAW, IPPROTO_ICMP> ICMPv4;
typedef protocol_traits<PF_INET, SOCK_RAW, IPPROTO_IGMP> IGMPv4;

///////////////////////////////////////////////////////////////////////////////

template<class PROTOCOL>
class socket_address
{
public:
    socket_address();
    explicit socket_address(const typename PROTOCOL::sockaddr_t& sa);
    socket_address(const char* node, const char* serv, int flags = 0);
    socket_address(const char* auth, int flags = 0);
#if 0
    socket_address(const char* node, ::uint16_t port, int flags = 0);
    socket_address(const char* node);
#endif
    //socket_address(const socket_address&);
    //socket_address& operator=(const socket_address&);
    //~socket_address();
    operator typename PROTOCOL::sockaddr_t&();
    operator const typename PROTOCOL::sockaddr_t&() const;
private:
    void makeipaddr_(const char* node, const char* serv, int flags);
    void makeipaddr_(const char* auth, int flags);
    typename PROTOCOL::sockaddr_t sa_;
};

// Implementations/specializations for Unix domain protocols
template<>
socket_address<UnixSTREAM>::socket_address(const char* auth, int /*flags*/);
template<>
socket_address<UnixDGRAM>::socket_address(const char* auth, int /*flags*/);

}       // namespace net

#include "socket_address.icc"

#endif  // !NET_SOCKET_ADDRESS_HH_
