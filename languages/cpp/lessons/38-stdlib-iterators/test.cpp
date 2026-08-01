#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"
#include <vector>

TEST_CASE("count_eq counts via iterators") {
    std::vector<int> v = {1, 2, 3, 2, 2};
    CHECK(count_eq(v.begin(), v.end(), 2) == 3);
    CHECK(count_eq(v.begin(), v.end(), 9) == 0);
    CHECK(count_eq(v.begin(), v.begin(), 1) == 0);   // 空区间
}
