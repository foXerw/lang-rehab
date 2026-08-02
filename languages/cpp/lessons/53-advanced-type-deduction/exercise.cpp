// 动手练习：补完 add，让 test.cpp 通过。不要改签名（尾置返回类型）。

// decltype(a + b) 推导出 a+b 的精确类型（如 int+double → double）。
template <typename A, typename B>
auto add(A a, B b) -> decltype(a + b) {
    // TODO: return a + b;
    return a;   // 占位：返回 a（类型不匹配时隐式转换，值错）
}
