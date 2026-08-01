#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("square is usable at compile time") {
    constexpr int compile_time = square(5);   // 编译期求值
    CHECK(compile_time == 25);
    CHECK(square(-3) == 9);
}

TEST_CASE("sum_range over a const range") {
    int a[] = {10, 20, 30};
    CHECK(sum_range(a, a + 3) == 60);
    CHECK(sum_range(a, a) == 0);
}
