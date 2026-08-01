#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("Counter encapsulates and mutates") {
    Counter c;                   // 调用构造函数
    CHECK(c.value() == 0);
    c.increment();
    c.increment();
    CHECK(c.value() == 2);
}
