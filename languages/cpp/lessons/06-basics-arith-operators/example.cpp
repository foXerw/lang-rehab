// 完整可运行示例：照着读。
#include <iostream>

bool is_even(int n) { return n % 2 == 0; }

int clamp(int x, int lo, int hi) {
    if (x < lo) return lo;
    if (x > hi) return hi;
    return x;
}

int main() {
    std::cout << std::boolalpha;

    // 算术 + 取模
    std::cout << "is_even(4) = " << is_even(4) << "\n";
    std::cout << "7 / 2 = " << (7 / 2) << "\n";   // 整数除法：截断为 3
    std::cout << "7 % 2 = " << (7 % 2) << "\n";   // 取模：1

    // 前置 vs 后置自增
    int i = 1;
    std::cout << "++i => " << (++i) << "\n";      // 前置：先自增再取值 → 2
    std::cout << "i++ => " << (i++) << "\n";      // 后置：先取值再自增 → 2（之后 i=3）

    // 关系 + 逻辑
    std::cout << std::boolalpha << "(3 < 5 && 5 < 10) = " << (3 < 5 && 5 < 10) << "\n";

    // 位运算（优先级坑：== 高于 &，务必加括号）
    std::cout << "(6 & 3) = " << (6 & 3) << "\n";   // 2

    std::cout << "clamp(-1, 0, 10) = " << clamp(-1, 0, 10) << "\n";
    return 0;
}
