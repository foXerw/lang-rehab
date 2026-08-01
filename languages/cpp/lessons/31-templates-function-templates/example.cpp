// 完整可运行示例：照着读。
#include <iostream>
#include <string>

template <typename T>
T max_of(const T& a, const T& b) {   // 一份代码，多种类型
    return a < b ? b : a;
}

int main() {
    std::cout << max_of(2, 3) << "\n";                          // 3   —— T=int
    std::cout << max_of(1.5, 2.5) << "\n";                      // 2.5 —— T=double
    std::cout << max_of(std::string("a"), std::string("b")) << "\n"; // b —— T=std::string
    return 0;
}
