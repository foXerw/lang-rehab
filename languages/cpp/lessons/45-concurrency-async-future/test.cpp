#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("async_double returns a future with the doubled value") {
    auto f = async_double(21);
    CHECK(f.get() == 42);   // get() 阻塞等待异步结果
}
