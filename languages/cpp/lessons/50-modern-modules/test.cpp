#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"
#include "exercise.cpp"

TEST_CASE("square computes x*x") {
    CHECK(square(5) == 25);
    CHECK(square(0) == 0);
    CHECK(square(-3) == 9);
}
