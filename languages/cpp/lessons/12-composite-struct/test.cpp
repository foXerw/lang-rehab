#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("distance_sq of two points") {
    CHECK(distance_sq({0, 0}, {3, 4}) == 25);
    CHECK(distance_sq({1, 1}, {1, 1}) == 0);
    CHECK(distance_sq({0, 0}, {5, 0}) == 25);
}
