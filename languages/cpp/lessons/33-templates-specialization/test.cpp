#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("TypeName picks the specialization for specific types") {
    CHECK(TypeName<int>::name() == "int");       // int 全特化
    CHECK(TypeName<double>::name() == "double"); // double 全特化
    CHECK(TypeName<char>::name() == "generic");  // 无特化 → 主模板
}
