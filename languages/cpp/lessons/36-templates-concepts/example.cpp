// 完整可运行示例：照着读。
#include <iostream>
#include <concepts>

template <std::integral T>
T doubled(T x) { return x + x; }     // 只接受整数类型

// 自定义 concept：可相加（演示用 requires 表达式）。
template <typename T>
concept Addable = requires(T a, T b) { a + b; };

template <Addable T>
T add(T a, T b) { return a + b; }

int main() {
    std::cout << doubled(5) << "\n";        // 10
    std::cout << doubled(7L) << "\n";       // 14
    std::cout << add(2, 3) << "\n";         // 5
    return 0;
}
