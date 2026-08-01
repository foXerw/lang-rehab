#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("is_even uses modulo") {
    CHECK(is_even(4));
    CHECK(!is_even(7));
    CHECK(is_even(0));
    CHECK(!is_even(-3));
}

TEST_CASE("clamps into range") {
    CHECK(clamp(5, 0, 10) == 5);
    CHECK(clamp(-1, 0, 10) == 0);
    CHECK(clamp(99, 0, 10) == 10);
}
