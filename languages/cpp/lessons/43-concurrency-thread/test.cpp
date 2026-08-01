#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("set_in_thread writes via a separate thread") {
    int x = 0;
    set_in_thread(&x, 42);
    CHECK(x == 42);   // join 后线程已完成，x 被设置
}
