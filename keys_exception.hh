#ifndef KEYS_EXCEPTION_HH_
#define KEYS_EXCEPTION_HH_

#include <exception>
#include <string>

namespace KEYS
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

}       // namespace KEYS

#include "keys_exception.icc"

#endif  // !KEYS_EXCEPTION_HH_
