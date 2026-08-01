#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("is_digits via regex") {
    CHECK(is_digits("123"));
    CHECK(is_digits("0"));
    CHECK_FALSE(is_digits("12a3"));
    CHECK_FALSE(is_digits(""));
    CHECK_FALSE(is_digits("  12"));
}
