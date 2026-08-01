#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"
#include <atomic>

TEST_CASE("atomic_add returns old value, updates atomically") {
    std::atomic<int> a(10);
    CHECK(atomic_add(&a, 5) == 10);   // 返回旧值 10
    CHECK(a.load() == 15);            // 新值 15
}
