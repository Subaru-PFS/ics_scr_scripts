#ifndef SMC_EXCEPTION_HH_
#define SMC_EXCEPTION_HH_

#include <exception>
#include <string>

namespace SMC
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

}       // namespace SMC

#include "smc_exception.icc"

#endif  // !SMC_EXCEPTION_HH_
