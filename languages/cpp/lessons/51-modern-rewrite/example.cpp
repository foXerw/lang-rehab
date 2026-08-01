// 完整可运行示例：综合 concepts + ranges 的现代写法。
#include <iostream>
#include <vector>
#include <ranges>
#include <concepts>
#include <algorithm>

template <std::ranges::range R>
int sum_positives(const R& r) {
    int s = 0;
    for (int x : r | std::views::filter([](int x) { return x > 0; })) s += x;
    return s;
}

int main() {
    std::vector<int> v = {-1, 2, -3, 4, 5};
    std::cout << sum_positives(v) << "\n";   // 11

    // 对比旧写法：手写循环 + if 判断
    // int s = 0; for (int x : v) if (x > 0) s += x;

    // 现代：ranges::sort 直接对容器排序（不用 begin/end）
    std::ranges::sort(v);
    for (int x : v) std::cout << x << " ";   // -3 -1 2 4 5
    std::cout << "\n";
    return 0;
}
