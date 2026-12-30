# SFINAE 与 if constexpr

## 学习目标
- 用 `if constexpr`（C++17）在编译期按类型分支——比经典 SFINAE 更简洁。
- 认识 SFINAE（替换失败不是错误）与 `std::enable_if`。

## 精读

**if constexpr**：条件在编译期求值；false 分支的代码**不编译**（不会报类型错误）。

```cpp
template <typename T>
std::string describe() {
    if constexpr (std::is_integral_v<T>) return "integral";
    else return "other";
}
describe<int>();      // "integral"
describe<double>();   // "other"
```

**经典 SFINAE**（替换失败不是错误）：用 `std::enable_if` 在模板参数上做条件——编译器匹配失败时静默跳过，不报错。

```cpp
template <typename T, typename = std::enable_if_t<std::is_integral_v<T>>>
T doubled(T x) { return x * 2; }   // 只对整数类型有效
```

`if constexpr` 比 SFINAE 简洁得多：一个函数体搞定，不用拆重载/特化。

## 常见坑
- **SFINAE 复杂、错误信息难读**：经典 SFINAE 的报错几百行；concepts（C++20）和 `if constexpr` 是更好的替代。
- **if constexpr 仍是编译期**：条件必须是常量表达式（类型 traits 返回 `bool`）。
- **false 分支必须编译通过或被丢弃**：`if constexpr` 的 false 分支不编译，所以可以放类型不安全的代码（仅对 true 分支的 T 才编译）。

## 动手
打开 `exercise.cpp`，按 `// TODO` 用 `if constexpr + is_integral_v` 分支，然后：

```bash
python rehab.py run --lang cpp 54-advanced-sfinae
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language)
- 本节引入标准：cpp17
- 上一节：类型推导深度 (decltype)
- 下一节：type traits
