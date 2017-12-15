#ifndef BOOST_PYTHON_TYPE_CONVERTER_HH_
#define BOOST_PYTHON_TYPE_CONVERTER_HH_

#include <vector>
#include "boost/python.hpp"

template<typename T> struct vector_to_list
{
    static PyObject* convert(const std::vector<T>& v);
};

#include "boost_python_type_converter.icc"

#endif  // !BOOST_PYTHON_TYPE_CONVERTER_HH_
