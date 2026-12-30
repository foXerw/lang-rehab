# C++23 亮点 (expected/print/deducing this)

## 学习目标
- 了解 C++23 三大亮点：`std::expected`、`std::print`、deducing this。
- 用 `std::optional` 做等价练习（expected 的前身）。

## 精读

### std::expected&lt;T, E&gt;

`optional<T>` 只表达"有/无"；`expected<T,E>` 成功带值 `T`、失败带错误 `E`——信息更丰富。

```cpp
// C++23（需 /std:c++latest）
std::expected<std::string, std::string> parse(const std::string& s) {
    if (s.empty()) return std::unexpected("empty input");
    return "parsed: " + s;
}
auto r = parse("hi");
if (r) r.value();        // "parsed: hi"
else r.error();          // 错误信息
```

本课用 `optional` 做等价练习（无法携带错误信息，但练习"有值/无值"的模式）。

### std::print

C++23 的 `std::print`（`<print>` 头文件）——格式化输出，安全（类型检查）、高效（一步格式化+输出）。

```cpp
// C++23
std::print("hello {} {}\n", 42, 3.14);
```

### deducing this

显式对象参数（`this` 推导）：让成员函数按值类别（`&`/`const&`/`&&`）自动推导 `this` 类型，减少 cv/引用重载。

```cpp
struct S {
    void foo(this S& self) { }            // 等价于 void foo() &
    void foo(this const S& self) { }      // 等价于 void foo() const
};
```

## 当前限制

> std::expected/print/deducing-this 需 `/std:c++latest`（C++23 模式）。本仓库用 C++20，故用 `std::optional` 做等价练习。语法概念完全一致。

## 动手
打开 `exercise.cpp`，按 `// TODO` 让 `greet(true)` 返回 `"hello"`、`greet(false)` 返回 `nullopt`，然后：

```bash
python rehab.py run --lang cpp 52-modern-cpp23
```

测试变绿即掌握（README 理解了 C++23 三大新特性）。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/cpp23)
- 本节引入标准：cpp23
- 上一节：用 concept/ranges/模块综合重写一例
