#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("dynamic_cast identifies the derived type safely") {
    Derived d;
    CHECK(derived_value_or_zero(&d) == 7);   // 实际是 Derived → 取到派生值
    Base b;
    CHECK(derived_value_or_zero(&b) == 0);   // 不是 Derived → 安全返回 0
}
