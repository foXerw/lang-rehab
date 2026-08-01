// 完整可运行示例：照着读。
// 注意：std::expected/std::print/deducing-this 需要 /std:c++latest。
// 本课用 std::optional 作等价演示（功能一致，语法略有差异）。
#include <iostream>
#include <optional>
#include <string>

std::optional<std::string> greet(bool ok) {
    if (ok) return "hello";
    return std::nullopt;
}

int main() {
    auto r = greet(true);
    if (r) std::cout << *r << "\n";   // hello

    // C++23 的 std::print（需 <print> + /std:c++latest）：
    // std::print("hello {}\n", 42);

    // C++23 的 deducing this（显式对象参数）：
    // struct S { void foo(this S& self) { } };

    std::cout << "C++23 features shown conceptually.\n";
    return 0;
}
