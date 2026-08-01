#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("value_at dereferences a pointer") {
    int x = 42;
    CHECK(value_at(&x) == 42);
    int y = -7;
    CHECK(value_at(&y) == -7);
}

TEST_CASE("sum_array walks an array via pointer") {
    int a[] = {1, 2, 3, 4, 5};
    CHECK(sum_array(a, 5) == 15);
    CHECK(sum_array(a, 0) == 0);
    CHECK(sum_array(a, -1) == 0);
}
