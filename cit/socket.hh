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

#ifndef NET_SOCKET_HH_
#define NET_SOCKET_HH_

#include <cstddef>
#include <string>
#include "socket_exception.hh"
#include "socket_address.hh"

namespace net
{

template<class PROTOCOL>
class socket
{
public:
    typedef int socket_type;
    enum { INVALID_SOCKET = -1 };
    socket();
    explicit socket(socket_type s);
    socket(const socket&) = delete;
    socket& operator=(const socket&) = delete;
    socket(socket&& s);
    socket& operator=(socket&& s);
    ~socket();
    operator socket_type();
    void open();
    void getsockopt(int level, int optname, void* optval, int* optlen) const;
    void setsockopt(int level, int optname, const void* optval, int optlen);
    //void ioctl();
    //void fcntl();
    void close();
    void shutdown(int how = 2 /* SHUT_RDWR */);
    void connect(const socket_address<PROTOCOL>& a);
    void bind(const socket_address<PROTOCOL>& a);
    void listen(int backlog = 1);
    socket_type accept();
    //socket_address<PROTOCOL> getsockname() const;
    //socket_address<PROTOCOL> getpeername() const;
    std::size_t read(void* buffer, std::size_t size);
    std::size_t write(const void* buffer, std::size_t size);
    std::size_t recv(void* buffer, std::size_t size, int flags = 0);
    std::size_t send(const void* buffer, std::size_t size, int flags = 0);
    std::size_t recvfrom(
        void* buffer, std::size_t size, int flags, socket_address<PROTOCOL>& a);
    std::size_t sendto(
        const void* buffer, std::size_t size, int flags,
        const socket_address<PROTOCOL>& a);
    void readn(void* buffer, std::size_t size);
    void writen(const void* buffer, std::size_t size);
    void recvn(void* buffer, std::size_t size, int flags = 0);
    void sendn(const void* buffer, std::size_t size, int flags = 0);
    std::string readline();
    std::string readline(char eol);
    std::string readline(const char* eol);
    void writeline(const std::string& l);
    std::string read();
    void write(const std::string& l);
private:
    static const char LF = '\n';
    static const char CR = '\r';
    void open_();
    socket_type s_;
};

}       // namespace net

#include "socket.icc"

#endif  // !NET_SOCKET_HH_
