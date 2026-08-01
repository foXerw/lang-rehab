#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("variadic sum_all adds all arguments") {
    CHECK(sum_all() == 0);
    CHECK(sum_all(1) == 1);
    CHECK(sum_all(1, 2, 3) == 6);
    CHECK(sum_all(1, 2, 3, 4, 5) == 15);
}
