# lambda 表达式

## 学习目标
- 用 lambda 写**匿名函数**（闭包）。
- 理解捕获子句（`[]` / `[=]` / `[&]` / `[name]` / `[&name]`）——按值 vs 按引用。

## 精读

**基本形式**：`[捕获](参数) -> 返回类型 { 函数体 }`（返回类型常可省略）。

```cpp
auto add = [](int a, int b) { return a + b; };
add(2, 3);    // 5
```

**捕获**：lambda 体里要用外部变量时，须在 `[]` 里声明捕获方式。

```cpp
int n = 5;
auto add_n = [n](int x) { return x + n; };   // 按值捕获 n（拷贝一份）
auto add_ref = [&n](int x) { n = x; };        // 按引用捕获 n（可改原变量）
```

捕获速记：`[=]` 全部按值；`[&]` 全部按引用；可混用 `[=, &n]`。

**作为返回值**：返回一个捕获了上下文的 lambda（闭包）：

```cpp
std::function<int(int)> adder(int n) { return [n](int x) { return x + n; }; }
```

## 常见坑
- **悬空引用捕获**：按引用捕获局部变量，而 lambda 的生命期超过该变量（如存进容器/异步）→ 悬空。需要长生命期时按值捕获或用智能指针。
- **`[=]`/`[&]` 全捕获**：省事但易意外捕获过多；显式列出更安全。
- **按值捕获的时机**：捕获的是**定义 lambda 时**的值快照，之后原变量改变不影响已捕获的副本。

## 动手
打开 `exercise.cpp`，按 `// TODO` 让 `adder(n)` 返回"加 n"的 lambda（按值捕获 n），然后：

```bash
python rehab.py run --lang cpp 18-funcs-lambda
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/functions)
- 本节引入标准：cpp11
- 上一节：函数指针与 std::function
- 下一节：泛型 lambda
