// 完整可运行示例：照着读。
#include <iostream>
#include <type_traits>

template <typename T>
bool is_int() { return std::is_same_v<T, int>; }

int main() {
    std::cout << std::boolalpha;
    std::cout << is_int<int>() << "\n";    // true
    std::cout << is_int<double>() << "\n"; // false

    // 常用 traits
    static_assert(std::is_integral_v<int>);        // int 是整数
    static_assert(std::is_floating_point_v<double>); // double 是浮点
    using T = std::remove_const_t<const int>;      // T = int（去掉 const）
    static_assert(std::is_same_v<T, int>);
    return 0;
}
