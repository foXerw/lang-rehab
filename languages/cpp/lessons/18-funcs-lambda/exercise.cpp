// 动手练习：补完 adder，让 test.cpp 通过。不要改签名。
#include <functional>

// 返回一个 lambda：把传入的 x 加上 n（按值捕获 n）。
std::function<int(int)> adder(int n) {
    // TODO: return [n](int x) { return x + n; };
    return [](int) { return 0; };   // 占位：dummy lambda
}
