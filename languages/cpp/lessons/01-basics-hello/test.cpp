#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("meaning_of_life returns 42") {
    CHECK(meaning_of_life() == 42);
}
