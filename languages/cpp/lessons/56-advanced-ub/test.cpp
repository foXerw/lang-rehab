#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"
#include "exercise.cpp"

TEST_CASE("safe_middle avoids UB") {
    int a[] = {1, 2, 3};
    CHECK(safe_middle(a, 3) == 2);
    CHECK(safe_middle(a, 1) == 1);
    CHECK(safe_middle(nullptr, 0) == 0);
    CHECK(safe_middle(a, 0) == 0);
}
