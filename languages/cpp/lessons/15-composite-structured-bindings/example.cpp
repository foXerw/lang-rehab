// 完整可运行示例：照着读。
#include <iostream>
#include <string>

struct Result { int code; std::string msg; };

Result make_result(int code) {
    if (code < 0) return {code, "error"};
    return {code, "ok"};
}

int main() {
    auto [code, msg] = make_result(42);       // 结构化绑定：一次解构
    std::cout << code << " " << msg << "\n";   // 42 ok

    auto [c2, m2] = make_result(-1);
    std::cout << c2 << " " << m2 << "\n";      // -1 error

    // 也能解构数组与 pair/tuple：
    int arr[2] = {7, 8};
    auto [a, b] = arr;
    std::cout << a << " " << b << "\n";        // 7 8
    return 0;
}
