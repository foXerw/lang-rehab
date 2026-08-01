#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("move ctor steals the resource and empties the source") {
    Buffer a(10);
    Buffer b(std::move(a));     // 移动构造：偷走 a 的数据
    CHECK(b.size() == 10);      // 资源归 b
    CHECK(a.size() == 0);       // a 被清空（移动后"有效但未指定"，本课约定为空）
}
