// 完整可运行示例：照着读。
#include <iostream>
#include <string>
#include <vector>

std::string sign_label(int n) {
    if (n > 0) return "positive";
    else if (n < 0) return "negative";
    else return "zero";
}

int sum_to(int n) {
    int s = 0;
    for (int i = 1; i <= n; ++i) s += i;
    return s;
}

int main() {
    std::cout << sign_label(7) << "\n"
              << sign_label(-2) << "\n"
              << sign_label(0) << "\n";
    std::cout << "sum_to(5) = " << sum_to(5) << "\n";

    // switch：注意每个 case 末尾的 break
    int code = 2;
    switch (code) {
        case 1: std::cout << "one\n"; break;
        case 2: std::cout << "two\n"; break;
        default: std::cout << "other\n"; break;
    }

    // range-for (C++11)：遍历容器，用 const auto& 避免拷贝
    for (const auto& x : std::vector<int>{1, 2, 3}) {
        std::cout << x << " ";
    }
    std::cout << "\n";
    return 0;
}
