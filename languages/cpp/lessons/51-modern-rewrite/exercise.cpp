// 动手练习：补完 sum_positives，让 test.cpp 通过。不要改签名。
#include <vector>
#include <ranges>
#include <concepts>

// 综合现代 C++：用 std::ranges::range 约束 + views::filter 过滤正数并求和。
template <std::ranges::range R>
int sum_positives(const R& r) {
    // TODO: 用 r | views::filter(正数谓词) 遍历并累加
    return 0;   // 占位
}
