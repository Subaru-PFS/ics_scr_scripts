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

#ifndef EXT_TIMESPEC_HH_
#define EXT_TIMESPEC_HH_

#include <ctime>

struct ::timespec& operator+=(struct ::timespec& lhs, const struct ::timespec& rhs);
struct ::timespec& operator+=(struct ::timespec& lhs, std::time_t rhs);
struct ::timespec operator+(struct ::timespec lhs, const struct ::timespec& rhs);
struct ::timespec operator+(struct ::timespec lhs, std::time_t rhs);
struct ::timespec operator+(std::time_t lhs, struct ::timespec rhs);
struct ::timespec& operator-=(struct ::timespec& lhs, const struct ::timespec& rhs);
struct ::timespec& operator-=(struct ::timespec& lhs, std::time_t rhs);
struct ::timespec operator-(struct ::timespec lhs, const struct ::timespec& rhs);
struct ::timespec operator-(struct ::timespec lhs, std::time_t rhs);
struct ::timespec operator-(std::time_t lhs, const struct ::timespec& rhs);
bool operator==(const struct ::timespec& lhs, const struct ::timespec& rhs);
bool operator!=(const struct ::timespec& lhs, const struct ::timespec& rhs);
bool operator<(const struct ::timespec& lhs, const struct ::timespec& rhs);
bool operator>(const struct ::timespec& lhs, const struct ::timespec& rhs);
bool operator<=(const struct ::timespec& lhs, const struct ::timespec& rhs);
bool operator>=(const struct ::timespec& lhs, const struct ::timespec& rhs);
bool operator==(const struct ::timespec& lhs, std::time_t rhs);
bool operator!=(const struct ::timespec& lhs, std::time_t rhs);
bool operator<(const struct ::timespec& lhs, std::time_t rhs);
bool operator>(const struct ::timespec& lhs, std::time_t rhs);
bool operator<=(const struct ::timespec& lhs, std::time_t rhs);
bool operator>=(const struct ::timespec& lhs, std::time_t rhs);
bool operator==(std::time_t lhs, const struct ::timespec& rhs);
bool operator!=(std::time_t lhs, const struct ::timespec& rhs);
bool operator<(std::time_t lhs, const struct ::timespec& rhs);
bool operator>(std::time_t lhs, const struct ::timespec& rhs);
bool operator<=(std::time_t lhs, const struct ::timespec& rhs);
bool operator>=(std::time_t lhs, const struct ::timespec& rhs);

#include "timespec.icc"

#endif  // !EXT_TIMESPEC_HH_
