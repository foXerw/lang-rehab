#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("increment mutates through a reference") {
    int v = 5;
    increment(v);
    CHECK(v == 6);
}

TEST_CASE("larger returns a mutable reference") {
    int a = 3, b = 9;
    larger(a, b) = 100;        // 通过返回的引用赋值
    CHECK(b == 100);
    CHECK(a == 3);
}
