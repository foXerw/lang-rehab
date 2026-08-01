#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("max_of overloads on parameter type") {
    CHECK(max_of(2, 3) == 3);          // 调用 int 版本
    CHECK(max_of(10, 4) == 10);
    CHECK(max_of(2.5, 1.5) == 2.5);    // 调用 double 版本
    CHECK(max_of(0.25, 0.9) == 0.9);
}
