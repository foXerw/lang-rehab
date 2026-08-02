#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"
#include "exercise.cpp"

TEST_CASE("safe_divide guards against zero") {
    CHECK(safe_divide(10, 2) == 5);
    CHECK(safe_divide(10, 0) == 0);
    CHECK(safe_divide(7, 2) == 3);
}
