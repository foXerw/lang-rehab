# constexpr / consteval / constinit

## 学习目标
- 用 `constexpr` 函数在**编译期**计算（C++14 起允许循环、局部变量）。
- 认识 `consteval`（强制编译期）与 `constinit`（编译期初始化全局/静态）。

## 精读

**constexpr 函数**：既可在编译期（实参为常量表达式时）也可在运行期调用。

```cpp
constexpr int factorial(int n) {
    int r = 1;
    for (int i = 2; i <= n; ++i) r *= i;   // C++14 起允许循环
    return r;
}

constexpr int f5 = factorial(5);   // 编译期求值 → 120（进 .rodata，零运行开销）
int n = 3;
factorial(n);                      // 运行期调用（n 非常量）
```

**consteval（C++20）**：强制编译期调用。若实参不是常量表达式 → 编译错误。

```cpp
consteval int square(int x) { return x * x; }
square(5);     // OK（5 是常量）
// square(n);  // 编译错误（n 非常量）
```

**constinit（C++20）**：保证全局/静态变量在编译期初始化（防止静态初始化顺序问题）。

## 常见坑
- **constexpr 不保证编译期****执行**：只有在**常量表达式上下文**（如 `constexpr int x = ...`、数组大小、模板参数）时才编译期求值；否则运行期。
- **C++11 constexpr 限制**：只允许单 `return`；C++14 起放松（循环、局部变量、if）。
- **consteval 更严**：所有调用都必须编译期可求值，否则编译失败。

## 动手
打开 `exercise.cpp`，按 `// TODO` 用循环实现 `factorial`（`constexpr` 标注让它编译期可用），然后：

```bash
python rehab.py run --lang cpp 48-modern-constexpr
```

测试变绿即掌握（`constexpr int f5 = factorial(5)` 在编译期求值）。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/cpp23)
- 本节引入标准：cpp14
- 下一节：三路比较 <=>
