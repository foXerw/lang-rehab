#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("unique_ptr owns a heap int via make_unique") {
    auto p = make_owner(42);
    REQUIRE(p != nullptr);      // 拥有一个堆 int
    CHECK(*p == 42);
}   // p 离开作用域：unique_ptr 析构自动 delete——无泄漏
