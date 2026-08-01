#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("constexpr factorial") {
    constexpr int f5 = factorial(5);   // 编译期求值
    CHECK(f5 == 120);
    CHECK(factorial(0) == 1);
    CHECK(factorial(3) == 6);
}
