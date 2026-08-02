#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"
#include "exercise.cpp"

TEST_CASE("describe via if constexpr + type traits") {
    CHECK(describe<int>() == "integral");
    CHECK(describe<double>() == "other");
    CHECK(describe<char>() == "integral");
}
