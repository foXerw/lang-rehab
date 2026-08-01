#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("color_name maps enum class values") {
    CHECK(color_name(Color::Red) == "red");
    CHECK(color_name(Color::Green) == "green");
    CHECK(color_name(Color::Blue) == "blue");
}
