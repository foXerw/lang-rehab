#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("function template max_of works for several types") {
    CHECK(max_of(2, 3) == 3);                               // int
    CHECK(max_of(1.5, 2.5) == 2.5);                         // double
    CHECK(max_of(std::string("a"), std::string("b")) == "b"); // std::string
}
