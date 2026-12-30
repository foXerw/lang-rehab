# 用 concept/ranges 综合重写一例

## 学习目标
- 综合运用 concepts（约束）+ ranges（视图/管道）+ `ranges::sort` 写现代 C++。
- 对比"旧写法"（手写循环、if 判断、begin/end）体会现代 C++ 的声明式优势。

## 精读

**旧写法 vs 现代写法**：

```cpp
std::vector<int> v = {-1, 2, -3, 4, 5};

// 旧：手写循环 + if
int s = 0;
for (int x : v) if (x > 0) s += x;   // s == 11

// 现代：ranges 管道
int s2 = 0;
for (int x : v | std::views::filter([](int x) { return x > 0; })) s2 += x;

// 现代：ranges 算法直接传容器
std::ranges::sort(v);   // 不用 v.begin(), v.end()
```

**concept 约束**：`template<std::ranges::range R>` 限定 `R` 必须是一个 range（有 begin/end），比 `template<typename R>` 更安全、错误信息更好。

**管道组合**：`v | filter | transform | take(3)` 声明式地表达"做什么"，而非"怎么做"。

## 常见坑
- **views 是惰性的**：不遍历不计算；需要结果时遍历或复制到容器。
- **概念太宽/太窄**：`std::ranges::range` 接受任何有 begin/end 的；要更精确可用 `std::ranges::forward_range` 等。
- **现代 != 总是更好**：简单场景手写循环可能更清晰；ranges/concepts 的价值在复杂管线和泛型代码。

## 动手
打开 `exercise.cpp`，按 `// TODO` 用 `r | views::filter(...)` 过滤正数并求和，然后：

```bash
python rehab.py run --lang cpp 51-modern-rewrite
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/cpp23)
- 本节引入标准：cpp20
- 上一节：modules
- 下一节：C++23 亮点 (expected/print/deducing this)
