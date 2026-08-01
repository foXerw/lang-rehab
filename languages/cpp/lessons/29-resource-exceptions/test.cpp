#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("double_or_throw returns n*2 for non-negative, throws for negative") {
    CHECK(double_or_throw(5) == 10);
    CHECK(double_or_throw(0) == 0);
    CHECK_THROWS_AS(double_or_throw(-1), std::invalid_argument);
}
