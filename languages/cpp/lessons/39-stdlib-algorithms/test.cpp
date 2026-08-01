#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"
#include <vector>

TEST_CASE("max_in via std::max_element") {
    CHECK(max_in({3, 1, 4, 1, 5}) == 5);
    CHECK(max_in({}) == 0);
    CHECK(max_in({-1, -2}) == -1);
}
