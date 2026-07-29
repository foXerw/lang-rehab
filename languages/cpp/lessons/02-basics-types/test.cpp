#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("add sums two ints") {
    CHECK(add(2, 3) == 5);
    CHECK(add(-1, 1) == 0);
}
