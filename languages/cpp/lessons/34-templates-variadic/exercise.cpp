// 动手练习：补完递归版，让 test.cpp 通过。不要改终止函数与签名。

// 终止：无参数时和为 0。
int sum_all() { return 0; }

// 递归：第一个参数 + 其余参数之和。
template <typename T, typename... Rest>
int sum_all(T first, Rest... rest) {
    // TODO: return first + sum_all(rest...);
    return 0;   // 占位
}
