#ifndef ETN_EXCEPTION_HH_
#define ETN_EXCEPTION_HH_

#include <exception>
#include <string>

namespace ETN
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

}       // namespace ETN

#include "etn_exception.icc"

#endif  // !ETN_EXCEPTION_HH_
