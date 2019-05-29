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

#ifndef SIGNAL_EXCEPTION_HH_
#define SIGNAL_EXCEPTION_HH_

#include <setjmp.h>
#include <signal.h>
#include <cstddef>
#include <exception>

namespace Signal
{

class Exception
    : public std::exception
{
public:
    Exception() {}
    virtual ~Exception() throw() {}
    virtual const char* what() const throw() { return "Signal::Exception"; }
};

class Hangup
    : public Exception
{
public:
    virtual const char* what() const throw() { return "SIGHUP"; }
};

class Interrupt
    : public Exception
{
public:
    virtual const char* what() const throw() { return "SIGINT"; }
};

class Quit
    : public Exception
{
public:
    virtual const char* what() const throw() { return "SIGQUIT"; }
};

class IllegalInstruction
    : public Exception
{
public:
    virtual const char* what() const throw() { return "SIGILL"; }
};

class Abort
    : public Exception
{
public:
    virtual const char* what() const throw() { return "SIGABRT"; }
};

class FloatingPointException
    : public Exception
{
public:
    virtual const char* what() const throw() { return "SIGFPE"; }
};

class SegmentationViolation
    : public Exception
{
public:
    virtual const char* what() const throw() { return "SIGSEGV"; }
};

class BrokenPipe
    : public Exception
{
public:
    virtual const char* what() const throw() { return "SIGPIPE"; }
};

class AlarmClock
    : public Exception
{
public:
    virtual const char* what() const throw() { return "SIGALRM"; }
};

class Termination
    : public Exception
{
public:
    virtual const char* what() const throw() { return "SIGTERM"; }
};

class UserDefined1
    : public Exception
{
public:
    virtual const char* what() const throw() { return "SIGUSR1"; }
};

class UserDefined2
    : public Exception
{
public:
    virtual const char* what() const throw() { return "SIGUSR2"; }
};

extern "C"
{

typedef void (*__SignalHandlerType)(int sig);

void __SignalHandler(int sig);

}

class __ExceptionGenerator
{
public:
    __ExceptionGenerator()
        : nsig_(0)
    {
        if (mdepth_ <= ndepth_)
            throw Exception();
        ++ndepth_;
    }
    ~__ExceptionGenerator()
    {
        disable();
        --ndepth_;
    }
    void trap(const int sig[], std::size_t nsig)
    {
        disable();
        if (msig_ < nsig)
            throw Exception();
        for (std::size_t i = 0; i != nsig; ++i)
            sig_[nsig_++] = sig[i];
    }
    void trap(int sig1)
    {
        disable();
        sig_[nsig_++] = sig1;
    }
    void trap(int sig1, int sig2)
    {
        disable();
        sig_[nsig_++] = sig1;
        sig_[nsig_++] = sig2;
    }
    void trap(int sig1, int sig2, int sig3)
    {
        disable();
        sig_[nsig_++] = sig1;
        sig_[nsig_++] = sig2;
        sig_[nsig_++] = sig3;
    }
    void trap(int sig1, int sig2, int sig3, int sig4)
    {
        disable();
        sig_[nsig_++] = sig1;
        sig_[nsig_++] = sig2;
        sig_[nsig_++] = sig3;
        sig_[nsig_++] = sig4;
    }
    void trap(int sig1, int sig2, int sig3, int sig4, int sig5)
    {
        disable();
        sig_[nsig_++] = sig1;
        sig_[nsig_++] = sig2;
        sig_[nsig_++] = sig3;
        sig_[nsig_++] = sig4;
        sig_[nsig_++] = sig5;
    }
    void trap(int sig1, int sig2, int sig3, int sig4, int sig5, int sig6)
    {
        disable();
        sig_[nsig_++] = sig1;
        sig_[nsig_++] = sig2;
        sig_[nsig_++] = sig3;
        sig_[nsig_++] = sig4;
        sig_[nsig_++] = sig5;
        sig_[nsig_++] = sig6;
    }
    void enable()
    {
        // Set signal handler(s).
        for (std::size_t i = 0; i != nsig_; ++i)
            handler_[ndepth_ - 1][i] = ::signal(sig_[i], __SignalHandler);
    }
    static ::sigjmp_buf context_[];
    static std::size_t ndepth_;
private:
    __ExceptionGenerator(const __ExceptionGenerator&);
    __ExceptionGenerator& operator=(const __ExceptionGenerator&);
    void disable()
    {
        // Restore signal handler(s).
        for (std::size_t i = 0; i != nsig_; ++i)
            ::signal(sig_[i], handler_[ndepth_ - 1][i]);
        nsig_ = 0;
    }
    friend void __SignalHandler(int sig);
    static const std::size_t mdepth_ = 128;
    static const std::size_t msig_ = 12;
    static __SignalHandlerType handler_[][msig_];
    int sig_[msig_];
    std::size_t nsig_;
};

}       // namespace Signal

// Usage:
//
//     try
//     {
//         // ...
//
//         __BeginSignalExceptionTryContext2(SIGINT, SIGALRM);
//
//         // ...
//     }
//     catch (const Signal::Interrupt&)
//     {
//         // ...
//     }
//     catch (const Signal::AlarmClock&)
//     {
//         // ...
//     }
//     catch (...)
//     {
//         // ...
//     }

// Trap all standard signals (except SIGKILL).
#define __BeginSignalExceptionTryContext \
    const int __sig[] = \
    { \
        SIGHUP, SIGINT, SIGQUIT, SIGILL, SIGABRT, SIGFPE, \
        SIGSEGV, SIGPIPE, SIGALRM, SIGTERM, SIGUSR1, SIGUSR2 \
    }; \
    const std::size_t __nsig = sizeof (__sig) / sizeof (int); \
    Signal::__ExceptionGenerator __f; \
    __f.trap(__sig, __nsig); \
    __ExceptionGeneratorImpl(__f);

#define __BeginSignalExceptionTryContext1(sig1) \
    Signal::__ExceptionGenerator __f; \
    __f.trap(sig1); \
    __ExceptionGeneratorImpl(__f);

#define __BeginSignalExceptionTryContext2(sig1, sig2) \
    Signal::__ExceptionGenerator __f; \
    __f.trap(sig1, sig2); \
    __ExceptionGeneratorImpl(__f);

#define __BeginSignalExceptionTryContext3(sig1, sig2, sig3) \
    Signal::__ExceptionGenerator __f; \
    __f.trap(sig1, sig2, sig3); \
    __ExceptionGeneratorImpl(__f);

#define __BeginSignalExceptionTryContext4(sig1, sig2, sig3, sig4) \
    Signal::__ExceptionGenerator __f; \
    __f.trap(sig1, sig2, sig3, sig4); \
    __ExceptionGeneratorImpl(__f);

#define __BeginSignalExceptionTryContext5(sig1, sig2, sig3, sig4, sig5) \
    Signal::__ExceptionGenerator __f; \
    __f.trap(sig1, sig2, sig3, sig4, sig5); \
    __ExceptionGeneratorImpl(__f);

#define __BeginSignalExceptionTryContext6(sig1, sig2, sig3, sig4, sig5, sig6) \
    Signal::__ExceptionGenerator __f; \
    __f.trap(sig1, sig2, sig3, sig4, sig5, sig6); \
    __ExceptionGeneratorImpl(__f);

// This can be embedded inside the member function trap() on Solaris/Sun C++.
#define __ExceptionGeneratorImpl(f) \
    switch (::sigsetjmp(f.context_[f.ndepth_ - 1], 1))  \
    { \
    case SIGHUP: throw Signal::Hangup(); \
    case SIGINT: throw Signal::Interrupt(); \
    case SIGQUIT: throw Signal::Quit(); \
    case SIGILL: throw Signal::IllegalInstruction(); \
    case SIGABRT: throw Signal::Abort(); \
    case SIGFPE: throw Signal::FloatingPointException(); \
    case SIGSEGV: throw Signal::SegmentationViolation(); \
    case SIGPIPE: throw Signal::BrokenPipe(); \
    case SIGALRM: throw Signal::AlarmClock(); \
    case SIGTERM: throw Signal::Termination(); \
    case SIGUSR1: throw Signal::UserDefined1(); \
    case SIGUSR2: throw Signal::UserDefined2(); \
    case 0: f.enable(); \
    }

#endif  // !SIGNAL_EXCEPTION_HH_
