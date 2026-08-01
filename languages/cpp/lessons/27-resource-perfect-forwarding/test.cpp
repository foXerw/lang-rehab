#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("perfect forwarding preserves value category") {
    int x = 5;
    CHECK(forward_to_target(x) == 1);     // 左值 → 转发到 target(const int&)
    CHECK(forward_to_target(42) == 2);    // 右值 → 转发到 target(int&&)
}
