// 完整可运行示例：照着读。
#include <iostream>

int safe_divide(int a, int b) {
    if (b == 0) return 0;   // 避免除零 UB
    return a / b;
}

int main() {
    std::cout << safe_divide(10, 2) << "\n";   // 5
    std::cout << safe_divide(10, 0) << "\n";   // 0（安全）
    return 0;
}
