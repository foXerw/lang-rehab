#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("sum_vector sums all elements") {
    CHECK(sum_vector({1, 2, 3}) == 6);
    CHECK(sum_vector({}) == 0);
    CHECK(sum_vector({5}) == 5);
    CHECK(sum_vector({-1, 1}) == 0);
}
