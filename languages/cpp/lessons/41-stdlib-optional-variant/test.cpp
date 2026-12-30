#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("optional: double_if_positive") {
    auto r1 = double_if_positive(5);
    REQUIRE(r1.has_value());
    CHECK(r1.value() == 10);

    auto r2 = double_if_positive(-3);
    CHECK_FALSE(r2.has_value());
    CHECK(r2.value_or(0) == 0);
}
