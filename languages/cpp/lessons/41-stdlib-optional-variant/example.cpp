// 完整可运行示例：照着读。
#include <iostream>
#include <optional>
#include <variant>
#include <tuple>
#include <string>

std::optional<int> double_if_positive(int n) {
    if (n > 0) return n * 2;
    return std::nullopt;
}

int main() {
    auto r = double_if_positive(5);
    if (r) std::cout << *r << "\n";               // 10
    std::cout << double_if_positive(-1).value_or(-1) << "\n";  // -1（无值用默认）

    // variant：持有多种可能类型之一
    std::variant<int, std::string> v = 42;
    std::cout << std::get<int>(v) << "\n";        // 42
    v = "hi";
    std::cout << std::get<std::string>(v) << "\n"; // hi

    // tuple：固定数量的异质值
    auto t = std::make_tuple(1, 2.5, std::string("x"));
    std::cout << std::get<0>(t) << " " << std::get<1>(t) << " " << std::get<2>(t) << "\n";  // 1 2.5 x
    return 0;
}
