// 完整可运行示例：照着读。
#include <iostream>
#include <string>
#include <type_traits>

template <typename T>
std::string describe() {
    if constexpr (std::is_integral_v<T>) return "integral";   // 编译期分支
    else return "other";
}

int main() {
    std::cout << describe<int>() << "\n";      // integral
    std::cout << describe<double>() << "\n";   // other
    return 0;
}
