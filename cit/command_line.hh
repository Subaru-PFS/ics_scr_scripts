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

#ifndef COMMAND_LINE_HH_
#define COMMAND_LINE_HH_

#include <cstring>
#include <sstream>
#include <string>
#include <vector>

class CommandLine
{
public:
    explicit CommandLine(const std::string& s);
    CommandLine(int argc, char** argv);
    //~CommandLine();
    char** argv() const;
    int argc() const;
    int find(const std::string& key) const;     // -1 if not found
    template<typename T> T get(const std::string& key, const T& val) const;
    std::string get(const std::string& key, const std::string& val) const;
    std::string get(const std::string& key, const char* val) const;
    //template<typename T> T get(const std::string& key) const;
private:
    //CommandLine();
    CommandLine(const CommandLine&);
    CommandLine& operator=(const CommandLine&);
    std::vector<char> args_;
    std::vector<char*> argv_;
    int argc_;
};

inline
CommandLine::CommandLine(const std::string& s)
    : argc_(0)
{
    args_.reserve(s.size() + 1);
    std::istringstream is(s);
    for (;;)
    {
        std::string arg;
        is >> arg;
        if (!is)
            break;
        args_.insert(args_.end(), arg.begin(), arg.end());
        args_.push_back('\0');
        argv_.push_back(&args_[args_.size() - 1] - arg.size());
        ++argc_;
    }
    argv_.push_back(static_cast<char*>(0));
}

inline
CommandLine::CommandLine(int argc, char** argv)
    : argc_(argc)
{
    std::size_t size = 0;
    for (int n = 0; n < argc; ++n)
        size += std::strlen(argv[n]) + 1;
    args_.reserve(size);
    for (int n = 0; n < argc; ++n)
    {
        const std::size_t len = std::strlen(argv[n]);
        args_.insert(args_.end(), argv[n], argv[n] + len);
        args_.push_back('\0');
        argv_.push_back(&args_[args_.size() - 1] - len);
    }
    argv_.push_back(static_cast<char*>(0));
}

inline char**
CommandLine::argv() const
{
    return const_cast<char**>(&argv_[0]);
}

inline int
CommandLine::argc() const
{
    return argc_;
}

inline int
CommandLine::find(const std::string& key) const
{
#if 0
    int n = argc_ - 1;
    for (; n >= 0; --n)
    {
        if (key == argv_[n])
            break;
        const char* p = std::strchr(argv_[n], '=');
        if (p && key.compare(0, key.size(), argv_[n], p - argv_[n]) == 0)
            break;
    }
    return n;
#endif
    for (int n = 0; n < argc_; ++n)
    {
        if (key == argv_[n])
            return n;
        const char* p = std::strchr(argv_[n], '=');
        if (p && key.compare(0, key.size(), argv_[n], p - argv_[n]) == 0)
            return n;
    }
    return -1;
}

template<typename T>
inline T
CommandLine::get(const std::string& key, const T& val) const
{
    for (int n = argc_ - 1; n >= 0; --n)
    {
        const char* p = std::strchr(argv_[n], '=');
        if (p && key.compare(0, key.size(), argv_[n], p - argv_[n]) == 0)
        {
            std::istringstream is(++p);
            T val_;
            is >> val_;
            return is ? val_ : val;
        }
    }
    return val;
}

inline std::string
CommandLine::get(const std::string& key, const std::string& val) const
{
    return get(key, val.c_str());
}

inline std::string
CommandLine::get(const std::string& key, const char* val) const
{
    for (int n = argc_ - 1; n >= 0; --n)
    {
        const char* p = std::strchr(argv_[n], '=');
        if (p && key.compare(0, key.size(), argv_[n], p - argv_[n]) == 0)
            return ++p;
    }
    return val;
}

#endif  // !COMMAND_LINE_HH_
