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

#ifndef NET_SOCKET_EXCEPTION_HH_
#define NET_SOCKET_EXCEPTION_HH_

#include <exception>
#include <string>

namespace net
{

class exception
    : public std::exception
{
public:
    exception();
    explicit exception(const std::string& s);
    explicit exception(int n);
    //exception(const exception&);
    //exception& operator=(const exception&);
    virtual ~exception() throw();
    virtual const char* what() const throw();
private:
    std::string s_;
};

class socket_already_in_use
    : public exception
{
public:
    socket_already_in_use();
};

class connection_closed_by_peer
    : public exception
{
public:
    connection_closed_by_peer();
};

class interrupted_system_call
    : public exception
{
public:
    interrupted_system_call();
};

class resource_temporarily_unavailable
    : public exception
{
public:
    resource_temporarily_unavailable();
};

}       // namespace net

#include "socket_exception.icc"

#endif  // !NET_SOCKET_EXCEPTION_HH_
