#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"
#include <string>

TEST_CASE("count_char counts occurrences") {
    CHECK(count_char("banana", 'a') == 3);
    CHECK(count_char("hello", 'l') == 2);
    CHECK(count_char("cpp", 'z') == 0);
    std::string s = "abracadabra";                      // std::string 隐式转 string_view
    CHECK(count_char(s, 'a') == 5);
}
