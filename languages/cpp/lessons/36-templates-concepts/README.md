# concepts 与约束

## 学习目标
- 用 **concept**（C++20）给模板参数加**命名约束**，替代晦涩的 SFINAE。
- 理解 `requires`、标准库 concept（如 `std::integral`）与更友好的错误信息。

## 精读

**用 concept 约束模板**：

```cpp
#include <concepts>

template <std::integral T>     // T 必须是整数类型（int/long/char…）
T doubled(T x) { return x + x; }

doubled(5);        // OK
doubled(7L);       // OK
// doubled(2.5);   // 编译错误：double 不满足 std::integral
```

**自定义 concept**：用 `requires` 表达式定义约束。

```cpp
template <typename T>
concept Addable = requires(T a, T b) { a + b; };   // 要求 a+b 合法

template <Addable T>
T add(T a, T b) { return a + b; }
```

**错误信息友好**：违反 concept 时，编译器会告诉你"不满足某某约束"，比 SFINAE 的几百行模板堆栈清晰得多。

## 常见坑
- **concept 是 C++20**：需编译器/标准支持（本仓库 C++20）。
- **`requires` 语法**：`requires (T a, T b) { 表达式; }` —— 注意分号与括号。
- **concept 不是运行期检查**：它在编译期决定模板能否实例化，不产生运行开销。

## 动手
打开 `exercise.cpp`，按 `// TODO` 让 `doubled` 返回 `x + x`（受 `std::integral` 约束），然后：

```bash
python rehab.py run --lang cpp 36-templates-concepts
```

测试变绿即掌握（`int`/`long` 通过；非整数类型会被 concept 拒绝）。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/templates)
- 本节引入标准：cpp20
- 上一节：类模板参数推导 CTAD
