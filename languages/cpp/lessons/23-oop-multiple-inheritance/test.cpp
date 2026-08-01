#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("virtual inheritance merges the diamond into one A") {
    D d;
    CHECK(d.from_a() == 42);
    // 虚继承下只有一个 A 子对象，d.value() 无二义：
    CHECK(d.value() == 42);
}
