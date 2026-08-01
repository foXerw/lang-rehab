#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("sign_label classifies sign") {
    CHECK(sign_label(5) == "positive");
    CHECK(sign_label(-3) == "negative");
    CHECK(sign_label(0) == "zero");
}

TEST_CASE("sum_to accumulates with a loop") {
    CHECK(sum_to(5) == 15);
    CHECK(sum_to(1) == 1);
    CHECK(sum_to(0) == 0);
    CHECK(sum_to(-2) == 0);
}
