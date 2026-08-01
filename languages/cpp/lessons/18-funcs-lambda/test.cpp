#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("adder returns a capturing lambda") {
    auto add5 = adder(5);       // 返回的 lambda 捕获了 5
    CHECK(add5(10) == 15);
    auto sub3 = adder(-3);      // 捕获 -3
    CHECK(sub3(10) == 7);
}
