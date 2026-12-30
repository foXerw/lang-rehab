#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("make_int allocates one int on the heap") {
    int* p = make_int(42);
    REQUIRE(p != nullptr);
    CHECK(*p == 42);
    delete p;            // 单对象：delete
}

TEST_CASE("make_array allocates and fills") {
    int* a = make_array(3, 7);
    REQUIRE(a != nullptr);
    CHECK(a[0] == 7);
    CHECK(a[1] == 7);
    CHECK(a[2] == 7);
    delete[] a;          // 数组：delete[]
}
