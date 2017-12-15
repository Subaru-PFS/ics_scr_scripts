#ifndef EATON_EXCEPTION_HH_
#define EATON_EXCEPTION_HH_

#include <exception>
#include <string>

namespace Eaton
{

class Exception
    : public std::exception
{
public:
    Exception();
    explicit Exception(const std::string& s);
    //Exception(const Exception&);
    //Exception& operator=(const Exception&);
    virtual ~Exception() throw();
    virtual const char* what() const throw();
private:
    std::string s_;
};

}       // namespace Eaton

#include "eaton_exception.icc"

#endif  // !EATON_EXCEPTION_HH_
