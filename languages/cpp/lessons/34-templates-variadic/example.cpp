// 完整可运行示例：照着读。
#include <iostream>

int sum_all() { return 0; }   // 递归终止

template <typename T, typename... Rest>
int sum_all(T first, Rest... rest) {
    return first + sum_all(rest...);   // 剥掉一个参数，递归剩下的
}

int main() {
    std::cout << sum_all(1, 2, 3, 4, 5) << "\n";   // 15
    std::cout << sum_all() << "\n";                // 0
    return 0;
}
