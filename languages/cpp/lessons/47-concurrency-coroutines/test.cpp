#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("coroutine double_task co_returns v*2") {
    auto t = double_task(21);
    CHECK(t.get() == 42);
}
