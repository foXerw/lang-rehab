// 完整可运行示例：照着读。
#include <iostream>

constexpr int factorial(int n) {
    int r = 1;
    for (int i = 2; i <= n; ++i) r *= i;
    return r;
}

int main() {
    constexpr int compile_time = factorial(5);   // 编译期算出 120
    std::cout << compile_time << "\n";
    int n = 3;
    std::cout << factorial(n) << "\n";   // 运行期调用（n 非编译期常量）
    return 0;
}
