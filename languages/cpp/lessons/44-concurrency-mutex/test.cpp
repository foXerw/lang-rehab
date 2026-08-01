#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("SafeCounter is mutex-protected") {
    SafeCounter c;
    c.increment(); c.increment(); c.increment();
    CHECK(c.get() == 3);
}
