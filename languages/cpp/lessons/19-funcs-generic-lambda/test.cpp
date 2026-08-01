#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"
#include <string>

TEST_CASE("generic lambda works across types") {
    auto add = make_adder();            // 一个闭包，对多种类型通用
    CHECK(add(2, 3) == 5);                              // int
    CHECK(add(1.5, 2.5) == 4.0);                        // double
    CHECK(add(std::string("x"), std::string("y")) == "xy");  // std::string
}
