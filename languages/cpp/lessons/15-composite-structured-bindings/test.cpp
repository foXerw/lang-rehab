#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("structured bindings unpack a result") {
    auto [code, msg] = make_result(42);      // 一次解构 struct
    CHECK(code == 42);
    CHECK(msg == "ok");

    auto [c2, m2] = make_result(-1);
    CHECK(c2 == -1);
    CHECK(m2 == "error");
}
