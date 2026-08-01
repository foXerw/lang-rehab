// 完整可运行示例：照着读。
#include <iostream>
#include <string>

auto make_adder() {
    return [](auto a, auto b) { return a + b; };   // 泛型 lambda：参数类型自动推导
}

int main() {
    auto add = make_adder();
    std::cout << add(2, 3) << "\n";                              // 5   (int)
    std::cout << add(1.5, 2.5) << "\n";                          // 4   (double，cout 默认精度)
    std::cout << add(std::string("x"), std::string("y")) << "\n"; // xy  (string)
    return 0;
}
