#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"
#include "exercise.cpp"

TEST_CASE("is_int via is_same_v") {
    CHECK(is_int<int>() == true);
    CHECK(is_int<long>() == false);
    CHECK(is_int<char>() == false);
}
