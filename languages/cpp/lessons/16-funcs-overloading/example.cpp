// 完整可运行示例：照着读。
#include <iostream>

int max_of(int a, int b) { return a > b ? a : b; }
double max_of(double a, double b) { return a > b ? a : b; }   // 同名重载

int main() {
    std::cout << max_of(2, 3) << "\n";          // 3   → int 重载
    std::cout << max_of(2.5, 1.5) << "\n";      // 2.5 → double 重载
    return 0;
}
