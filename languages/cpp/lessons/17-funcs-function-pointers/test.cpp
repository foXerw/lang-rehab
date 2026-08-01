#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("apply calls through a function pointer") {
    CHECK(apply(dbl, 21) == 42);
    CHECK(apply(dbl, -5) == -10);
    CHECK(apply(dbl, 0) == 0);
}
