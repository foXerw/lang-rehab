#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("BankAccount maintains the non-negative invariant") {
    BankAccount a;
    CHECK(a.balance() == 0);
    a.deposit(100);
    CHECK(a.balance() == 100);
    CHECK(a.withdraw(50));      // 够：扣 50
    CHECK(a.balance() == 50);
    CHECK(!a.withdraw(100));    // 不够：拒绝，余额不变
    CHECK(a.balance() == 50);
}
