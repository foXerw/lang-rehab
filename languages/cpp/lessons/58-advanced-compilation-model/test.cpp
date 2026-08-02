#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"
#include "exercise.cpp"

TEST_CASE("computed_value returns the answer") {
    CHECK(computed_value() == 42);
}
