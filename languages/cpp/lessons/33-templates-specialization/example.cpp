// 完整可运行示例：照着读。
#include <iostream>
#include <string>

template <typename T>
struct TypeName { static std::string name() { return "generic"; } };   // 主模板

template <>
struct TypeName<int>    { static std::string name() { return "int"; } };     // 全特化

template <>
struct TypeName<double> { static std::string name() { return "double"; } };  // 全特化

int main() {
    std::cout << TypeName<int>::name() << "\n";     // int
    std::cout << TypeName<double>::name() << "\n";  // double
    std::cout << TypeName<char>::name() << "\n";    // generic（主模板）
    return 0;
}
