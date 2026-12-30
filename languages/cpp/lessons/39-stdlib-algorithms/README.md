# &lt;algorithm&gt;

## 学习目标
- 用 `std::sort`、`std::find`、`std::max_element` 等通用算法。
- 理解算法在迭代器区间上操作，返回迭代器或值。

## 精读

**通用算法**：`<algorithm>` 提供大量在 `[first, last)` 上操作的函数，配合任意容器。

```cpp
#include <algorithm>

std::vector<int> v = {3, 1, 4, 1, 5};

std::sort(v.begin(), v.end());                   // 排序（原地）
*std::max_element(v.begin(), v.end());           // 最大值（返回迭代器）
std::find(v.begin(), v.end(), 3);                // 查找（返回迭代器或 end）
std::count(v.begin(), v.end(), 1);               // 计数
```

**返回迭代器的算法**：`find`/`max_element`/`min_element` 返回迭代器——找不到时返回 `end()`，需先判空再解引用。

## 常见坑
- **忘记 `#include <algorithm>`**：许多常用函数（`sort`、`max`、`find`）在这里。
- **解引用 `end()` 是 UB**：`find` 没找到返回 `end()`，先 `it != end()` 再 `*it`。
- **空区间**：`max_element` 对空区间返回 `begin()`（==`end()`），解引用 UB——先判空。

## 动手
打开 `exercise.cpp`，按 `// TODO` 用 `std::max_element` 返回最大值（注意空区间），然后：

```bash
python rehab.py run --lang cpp 39-stdlib-algorithms
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/algorithm)
- 本节引入标准：cpp98
- 上一节：迭代器
- 下一节：ranges
