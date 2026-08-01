// 完整可运行示例：照着读。
#include <iostream>
#include <utility>

int target(const int&) { return 1; }   // 左值重载
int target(int&&)      { return 2; }   // 右值重载

template <typename T>
int forward_to_target(T&& arg) {
    return target(std::forward<T>(arg));   // 保持实参的值类别转发
}

int main() {
    int x = 5;
    std::cout << forward_to_target(x) << "\n";    // 1（左值）
    std::cout << forward_to_target(42) << "\n";   // 2（右值）
    return 0;
}
