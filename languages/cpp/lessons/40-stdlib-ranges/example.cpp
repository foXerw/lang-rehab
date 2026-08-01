// 完整可运行示例：照着读。
#include <iostream>
#include <vector>
#include <ranges>

int count_evens(const std::vector<int>& v) {
    int n = 0;
    for (int x : v | std::views::filter([](int x) { return x % 2 == 0; }))
        ++n;
    return n;
}

int main() {
    std::vector<int> v = {1, 2, 3, 4, 5, 6};
    std::cout << count_evens(v) << "\n";   // 3

    // 管道组合：过滤偶数 → 每个乘 2
    for (int x : v | std::views::filter([](int x) { return x % 2 == 0; })
                    | std::views::transform([](int x) { return x * 2; })) {
        std::cout << x << " ";             // 4 8 12
    }
    std::cout << "\n";
    return 0;
}
