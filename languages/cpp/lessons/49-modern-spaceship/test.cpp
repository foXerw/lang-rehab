#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"
#include "exercise.cpp"

TEST_CASE("is_newer via spaceship-generated >") {
    CHECK(is_newer({2, 0}, {1, 0}) == true);
    CHECK(is_newer({1, 0}, {1, 0}) == false);
    CHECK(is_newer({0, 9}, {1, 0}) == false);
}
