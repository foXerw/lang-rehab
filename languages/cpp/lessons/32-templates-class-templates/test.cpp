#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("class template Box holds a value") {
    Box<int> bi(42);
    CHECK(bi.get() == 42);
    Box<std::string> bs("hi");
    CHECK(bs.get() == "hi");
}
