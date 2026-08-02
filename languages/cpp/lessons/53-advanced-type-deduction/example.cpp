// 完整可运行示例：照着读。
#include <iostream>
#include <type_traits>

template <typename A, typename B>
auto add(A a, B b) -> decltype(a + b) {   // 尾置返回类型：用 decltype 精确推导
    return a + b;
}

int main() {
    std::cout << add(2, 3) << "\n";       // 5   —— int + int → int
    std::cout << add(2, 3.5) << "\n";     // 5.5 —— int + double → double

    // decltype：推导表达式的类型
    int x = 42;
    decltype(x) y = 10;                    // y 是 int
    decltype(x + 1.0) z = 0;              // z 是 double
    std::cout << y << " " << z << "\n";
    return 0;
}
