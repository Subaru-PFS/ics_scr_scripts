#ifndef AA_EXCEPTION_HH_
#define AA_EXCEPTION_HH_

#include <exception>
#include <string>

namespace AA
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

}       // namespace AA

#include "aa_exception.icc"

#endif  // !AA_EXCEPTION_HH_
