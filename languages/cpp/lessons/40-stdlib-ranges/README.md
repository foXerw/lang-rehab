# ranges

## 学习目标
- 用 C++20 **ranges 视图**（`views::filter`、`views::transform`）惰性地过滤/变换序列。
- 用管道运算符 `|` 组合视图。

## 精读

**视图（view）**：对容器的惰性、不拥有视图——不拷贝数据，遍历时即时计算。

```cpp
#include <ranges>

std::vector<int> v = {1, 2, 3, 4, 5, 6};

// 过滤偶数
for (int x : v | std::views::filter([](int x) { return x % 2 == 0; })) {
    // 2, 4, 6
}

// 管道组合：过滤偶数 → 乘 2
for (int x : v | std::views::filter(is_even)
                | std::views::transform([](int x) { return x * 2; })) {
    // 4, 8, 12
}
```

**管道 `|`**：像 Unix 管道，左操作数是范围/视图，右操作数是视图适配器，可链式组合。

**ranges 算法**：`std::ranges::sort(v)` 直接传容器（不用 `begin/end`）。

## 常见坑
- **视图是惰性的**：不存数据，遍历多少算多少；遍历结束后视图本身不持有结果。
- **管道顺序**：先 filter 再 transform 与先 transform 再 filter 结果不同。
- **C++20**：需要编译器/标准支持（本仓库 C++20）。

## 动手
打开 `exercise.cpp`，按 `// TODO` 用 `v | std::views::filter(...)` 遍历偶数并计数，然后：

```bash
python rehab.py run --lang cpp 40-stdlib-ranges
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/algorithm)
- 本节引入标准：cpp20
- 上一节：<algorithm>
- 下一节：optional/variant/any/tuple
