#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"
#include "exercise.cpp"
#include <vector>

TEST_CASE("sum_positives via ranges views::filter") {
    CHECK(sum_positives(std::vector{-1, 2, -3, 4, 5}) == 11);
    CHECK(sum_positives(std::vector{-1, -2}) == 0);
    CHECK(sum_positives(std::vector<int>{}) == 0);
}
