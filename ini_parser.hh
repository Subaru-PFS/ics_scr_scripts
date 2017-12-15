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

#ifndef INI_PARSER_HH_
#define INI_PARSER_HH_

#include <exception>
#include <iostream>
#include <string>
#include "boost/property_tree/exceptions.hpp"
#include "boost/property_tree/ptree.hpp"
#include "boost/property_tree/ini_parser.hpp"

class IniParser
{
public:
    class Exception
        : std::exception
    {
    public:
        explicit Exception(const char* s);
        virtual ~Exception() throw();
        virtual const char* what() const throw();
    private:
        std::string s_;
    };
    class ParserError
        : public Exception
    {
    public:
        explicit ParserError(const char* s);
    };
    class BadPath
        : public Exception
    {
    public:
        explicit BadPath(const char* s);
    };
    class BadData
        : public Exception
    {
    public:
        explicit BadData(const char* s);
    };
    explicit IniParser(const std::string& filename);
    explicit IniParser(std::istream& is);
    //IniParser(const IniParser&);
    //IniParser& operator=(const IniParser&);
    //~IniParser();
    template<typename T> T get(
        const std::string& section,
        const std::string& key) const;
    template<typename T> T get(
        const std::string& section,
        const std::string& key,
        const T& value) const;
    // Overload for const char*.
    std::string get(
        const std::string& section,
        const std::string& key,
        const char* value) const;
private:
    boost::property_tree::ptree pt_;
};

///////////////////////////////////////////////////////////////////////////////

inline
IniParser::Exception::Exception(const char* s)
    : s_(s)
{
}

inline
IniParser::Exception::~Exception() throw()
{
}

inline const char*
IniParser::Exception::what() const throw()
{
    return s_.c_str();
}

inline
IniParser::ParserError::ParserError(const char* s)
    : Exception(s)
{
}

inline
IniParser::BadPath::BadPath(const char* s)
    : Exception(s)
{
}

inline
IniParser::BadData::BadData(const char* s)
    : Exception(s)
{
}

inline
IniParser::IniParser(const std::string& filename)
{
    try
    {
        boost::property_tree::read_ini(filename, pt_);
    }
    catch (const boost::property_tree::ini_parser_error& e)
    {
        throw ParserError(e.what());
    }
}

inline
IniParser::IniParser(std::istream& is)
{
    try
    {
        boost::property_tree::read_ini(is, pt_);
    }
    catch (const boost::property_tree::ini_parser_error& e)
    {
        throw ParserError(e.what());
    }
}

template<typename T>
inline T
IniParser::get(
    const std::string& section,
    const std::string& key) const
{
    try
    {
        return pt_.get<T>(
            boost::property_tree::path(section + ':' + key, ':'));
    }
    catch (const boost::property_tree::ptree_bad_path& e)
    {
        throw BadPath(e.what());
    }
    catch (const boost::property_tree::ptree_bad_data& e)
    {
        throw BadData(e.what());
    }
}

template<typename T>
inline T
IniParser::get(
    const std::string& section,
    const std::string& key,
    const T& value) const
{
    try
    {
        return get<T>(section, key);
    }
    catch (const BadPath&)
    {
        return value;
    }
}

// Overload for const char*.
inline std::string
IniParser::get(
    const std::string& section,
    const std::string& key,
    const char* value) const
{
    try
    {
        return get<std::string>(section, key);
    }
    catch (const BadPath&)
    {
        return value;
    }
}

#endif  // !INI_PARSER_HH_
