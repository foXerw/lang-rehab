#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"
#include "exercise.cpp"

TEST_CASE("add with decltype return type") {
    CHECK(add(2, 3) == 5);
    CHECK(add(2, 3.5) == 5.5);
    CHECK(add(1.5, 2.5) == 4.0);
}
