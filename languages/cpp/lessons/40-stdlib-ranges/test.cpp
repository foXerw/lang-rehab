#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"
#include <vector>

TEST_CASE("count_evens via ranges views::filter") {
    CHECK(count_evens({1, 2, 3, 4, 5, 6}) == 3);
    CHECK(count_evens({1, 3, 5}) == 0);
    CHECK(count_evens({}) == 0);
    CHECK(count_evens({2, 4, 8}) == 3);
}
