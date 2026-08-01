#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("next_id returns increasing ids via a static local") {
    CHECK(next_id() == 1);
    CHECK(next_id() == 2);
    CHECK(next_id() == 3);
}
