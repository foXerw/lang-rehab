#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("RAII: ctor acquires, dtor releases at scope exit") {
    CHECK(Tracker::live() == 0);
    {
        Tracker a;
        Tracker b;
        CHECK(Tracker::live() == 2);     // 构造两个 → 计数 2
    }
    CHECK(Tracker::live() == 0);         // 出作用域：dtor 自动调用 → 归 0
}
