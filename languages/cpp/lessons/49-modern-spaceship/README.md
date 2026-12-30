# 三路比较 &lt;=&gt;

## 学习目标
- 用 `operator<=>`（spaceship 运算符）一次性为类型生成全部比较（`<` `<=` `>` `>=` `==` `!=`）。
- 理解三路比较的返回类型（strong/weak/partial ordering）。

## 精读

**`= default`**：编译器自动生成三路比较，并派生出全部六个比较运算符。

```cpp
#include <compare>

struct Version {
    int major;
    int minor;
    auto operator<=>(const Version&) const = default;   // 一行搞定
};

Version v1{2, 0}, v2{1, 5};
v1 > v2;    // true（自动生成）
v1 == v2;   // false（自动生成）
```

**返回类型**：`<=>` 返回一个 ordering 对象：
- `std::strong_ordering`（int 等精确类型）：`less`/`equal`/`greater`。
- `std::weak_ordering`（大小写不敏感比较等）。
- `std::partial_ordering`（浮点，含 `unordered`）。

**优势**：以前要手写 6 个运算符（或 2 个 + 复用），现在一行 `= default`。

## 常见坑
- **C++20**：需编译器/标准支持（本仓库 C++20）。
- **自定义比较**：`= default` 按成员顺序比较（类似字典序）；要自定义逻辑须手写 `operator<=>` 体。
- **`==` 独立**：C++20 起，即使不写 `<=>`，也可以单独 `= default` `operator==`。

## 动手
打开 `exercise.cpp`，按 `// TODO` 让 `is_newer` 用 `a > b`（由 `<=>` 自动生成），然后：

```bash
python rehab.py run --lang cpp 49-modern-spaceship
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/cpp23)
- 本节引入标准：cpp20
- 上一节：constexpr/consteval/constinit
- 下一节：modules
