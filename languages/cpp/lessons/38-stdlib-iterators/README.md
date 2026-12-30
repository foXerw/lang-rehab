# 迭代器

## 学习目标
- 理解迭代器：统一遍历各类容器的"指针抽象"。
- 会用 `begin()/end()` 与区间 `[first, last)`。

## 精读

**迭代器区间**：`[first, last)` 是半开区间——`first` 到 `last` 之前（不含 `last`）。

```cpp
std::vector<int> v = {1, 2, 3};
for (auto it = v.begin(); it != v.end(); ++it) {
    *it;     // 解引用取值
}
```

**range-for 的底层**：`for (int x : v)` 等价于用 `v.begin()`/`v.end()` 遍历。

**迭代器类别**：输入/前向/双向/随机访问——不同容器提供不同类别（`list` 是双向、`vector` 是随机访问）。

## 常见坑
- **`end()` 不可解引用**：它指向" past-the-end"，`*v.end()` 是 UB。
- **迭代器失效**：容器结构改变（如 `vector` 扩容、`erase`）后旧迭代器可能失效。
- **类别不匹配**：有些算法要求随机访问迭代器（如 `std::sort`），传 `list` 迭代器会编译错。

## 动手
打开 `exercise.cpp`，按 `// TODO` 遍历 `[first, last)` 统计等于 `value` 的个数，然后：

```bash
python rehab.py run --lang cpp 38-stdlib-iterators
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/algorithm)
- 本节引入标准：cpp98
- 上一节：容器总览 (vector/map/unordered_map)
- 下一节：<algorithm>
