#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("add returns the sum") {
    CHECK(add(2, 3) == 5);
    CHECK(add(-1, 1) == 0);
}

TEST_CASE("triple mutates through a reference") {
    int v = 4;
    triple(v);
    CHECK(v == 12);
}

TEST_CASE("greet uses default and override") {
    CHECK(greet("Ada") == "Hello, Ada");
    CHECK(greet("Ada", "Hi") == "Hi, Ada");
}
