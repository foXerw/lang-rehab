// 完整可运行示例：照着读。
#include <iostream>
#include <functional>

std::function<int(int)> adder(int n) {
    return [n](int x) { return x + n; };   // 按值捕获 n，返回闭包
}

int main() {
    auto add5 = adder(5);        // 一个捕获了 5 的闭包
    std::cout << add5(10) << "\n";   // 15

    int factor = 3;
    auto times = [factor](int x) { return x * factor; };   // 按值捕获 factor
    std::cout << times(4) << "\n";    // 12

    int total = 0;
    auto add_ref = [&total](int x) { total += x; };        // 按引用捕获 total
    add_ref(1); add_ref(2);
    std::cout << total << "\n";       // 3
    return 0;
}
