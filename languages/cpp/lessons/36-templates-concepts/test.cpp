#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("doubled works for integral types via std::integral") {
    CHECK(doubled(5) == 10);       // int
    CHECK(doubled(7L) == 14L);     // long 也是 integral
}
