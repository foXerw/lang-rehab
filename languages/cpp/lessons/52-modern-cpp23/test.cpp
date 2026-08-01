#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"
#include "exercise.cpp"

TEST_CASE("greet returns optional as expected-precursor") {
    CHECK(greet(true).value() == "hello");
    CHECK_FALSE(greet(false).has_value());
}
