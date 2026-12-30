# optional / variant / any / tuple

## 学习目标
- 用 `std::optional<T>` 表达"可能有值也可能没有"。
- 认识 `std::variant`（类型安全的联合体）、`std::tuple`（异质值组）。

## 精读

**optional**：要么持有一个 `T`，要么为空（`nullopt`）。比裸指针/特殊值更语义化。

```cpp
std::optional<int> double_if_positive(int n) {
    if (n > 0) return n * 2;
    return std::nullopt;
}
auto r = double_if_positive(5);
r.has_value();       // true
r.value();           // 10（空时抛 bad_optional_access）
r.value_or(0);       // 10（空时返回参数）
*r;                  // 10（空时解引用是 UB）
```

**variant**：持有一组类型中的**恰好一种**（类型安全的 union）。

```cpp
std::variant<int, std::string> v = 42;
std::get<int>(v);        // 42
v = "hi";
std::get<std::string>(v); // hi
```

**tuple**：固定数量的异质值。

```cpp
auto t = std::make_tuple(1, 2.5, std::string("x"));
std::get<0>(t);          // 1
```

## 常见坑
- **解引用空 optional 是 UB**：用 `has_value()`/`value()`/`value_or()` 安全访问。
- **variant 类型不匹配抛异常**：`std::get<T>` 类型不对抛 `bad_variant_access`。
- **用 `*optional` 前忘了判空**：和裸指针一样危险。

## 动手
打开 `exercise.cpp`，按 `// TODO` 让 `double_if_positive` 在 `n>0` 时返回 `n*2`、否则返回 `nullopt`，然后：

```bash
python rehab.py run --lang cpp 41-stdlib-optional-variant
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/algorithm)
- 本节引入标准：cpp17
- 上一节：ranges
- 下一节：string 与正则
