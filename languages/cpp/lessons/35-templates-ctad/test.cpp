#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("CTAD deduces Pair<int,double> from (1, 2.5)") {
    Pair p(1, 2.5);          // CTAD：省去 Pair<int,double>
    CHECK(p.first == 1);
    CHECK(p.second == 2.5);
    CHECK(get_second() == 2.5);
}
