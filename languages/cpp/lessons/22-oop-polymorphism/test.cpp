#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("virtual speak dispatches dynamically via base reference") {
    Dog d;
    Cat c;
    Animal a;
    CHECK(call(d) == "Woof");     // 基类引用 → 派生 speak
    CHECK(call(c) == "Meow");
    CHECK(call(a) == "...");      // 基类自己的版本
}
