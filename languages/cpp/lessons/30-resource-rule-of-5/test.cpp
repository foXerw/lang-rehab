#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("rule of 5: dtor + move ctor manage the heap resource") {
    Owner a(42);
    Owner b(std::move(a));     // 移动构造：偷走 a 的资源
    CHECK(b.value() == 42);    // 资源归 b
    CHECK(a.value() == -1);    // a 被清空
}   // a、b 析构：b 释放资源，a 的指针已空——不会双删
