# 类型推导深度 (decltype)

## 学习目标
- 用 `decltype(expr)` 精确推导表达式的类型。
- 用尾置返回类型 `auto f(...) -> decltype(...)` 让编译器推导函数返回类型。

## 精读

**decltype**：给出表达式的**精确类型**（包括引用/const）。

```cpp
int x = 42;
decltype(x) y;        // y: int
decltype(x + 1.0) z;  // z: double（int+double 结果）
int& r = x;
decltype(r) s = y;    // s: int&（引用）
```

**尾置返回类型**：先声明参数，再用 `decltype(expr)` 推导返回类型——适合模板函数。

```cpp
template <typename A, typename B>
auto add(A a, B b) -> decltype(a + b) {   // 返回 a+b 的精确类型
    return a + b;
}
add(2, 3.5);   // 返回 double（int+double）
```

**auto（C++14）**：`auto f(...)` 让编译器从 `return` 推导；但多条 return 须一致。`decltype(auto)`（C++14）保留引用/const。

## 常见坑
- **decltype(x) vs decltype((x))**：`decltype(x)` 是 `int`；`decltype((x))` 是 `int&`（加括号变成 lvalue 表达式）。
- **auto 去引用/const**：`auto y = x;` 中 y 是 `int`（非引用、非 const）。要保留用 `decltype(auto)` 或 `auto&`。
- **多条 return 推导冲突**：C++14 `auto` 返回要求所有 return 类型一致。

## 动手
打开 `exercise.cpp`，按 `// TODO` 让 `add` 返回 `a + b`（返回类型已由 `decltype` 声明），然后：

```bash
python rehab.py run --lang cpp 53-advanced-type-deduction
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language)
- 本节引入标准：cpp11
- 下一节：SFINAE 与 if constexpr
