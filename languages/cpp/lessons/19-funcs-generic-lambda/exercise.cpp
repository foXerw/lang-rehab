// 动手练习：补完 make_adder，让 test.cpp 通过。不要改签名。
#include <string>

// 返回一个泛型 lambda：对任意可相加的 a、b 返回 a+b。
auto make_adder() {
    // TODO: return [](auto a, auto b) { return a + b; };
    return [](auto a, auto b) { return a; };   // 占位：泛型但只返回 a（编译、值错）
}
