// 完整可运行示例：照着读。
#include <iostream>

int safe_middle(const int* arr, int n) {
    if (!arr || n <= 0) return 0;   // 避免空指针/越界的 UB
    return arr[n / 2];
}

int main() {
    int a[] = {1, 2, 3};
    std::cout << safe_middle(a, 3) << "\n";   // 2
    std::cout << safe_middle(nullptr, 0) << "\n"; // 0（安全，不崩溃）

    // 常见 UB 举例（千万别写）：
    // int* p = nullptr; *p;           // 空指针解引用 → UB
    // int x = INT_MAX + 1;            // 有符号溢出 → UB
    // int b[3]; b[100];               // 越界 → UB
    return 0;
}
