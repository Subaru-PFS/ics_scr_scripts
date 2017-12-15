#ifndef KEYSIGHT_EXCEPTION_HH_
#define KEYSIGHT_EXCEPTION_HH_

#include <exception>
#include <string>

namespace Keysight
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

}       // namespace Keysight

#include "keysight_exception.icc"

#endif  // !KEYSIGHT_EXCEPTION_HH_
