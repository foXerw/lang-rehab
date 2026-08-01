#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("Dog inherits Animal's interface and overrides speak") {
    Dog d("Rex");
    CHECK(d.name() == "Rex");      // 继承自 Animal 的方法
    CHECK(d.speak() == "Woof");    // Dog 自己的版本

    Animal a("Cat");
    CHECK(a.name() == "Cat");
    CHECK(a.speak() == "...");     // 基类自己的版本（未被多态影响）
}
