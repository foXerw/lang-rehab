# 可变参数模板

## 学习目标
- 用**参数包** `typename... Args` / `Args... args` 接收任意数量实参。
- 用递归 + 终止函数处理包；会用 `sizeof...(args)` 数个数。

## 精读

**参数包**：`typename... Rest` 是类型包，`Rest... rest` 是值包。

```cpp
int sum_all() { return 0; }   // 终止：包为空时

template <typename T, typename... Rest>
int sum_all(T first, Rest... rest) {
    return first + sum_all(rest...);   // 剥第一个，递归剩下的
}

sum_all(1, 2, 3);   // 1 + sum_all(2,3) → 1 + 2 + sum_all(3) → 1+2+3+sum_all() → 6
```

**sizeof...**：`sizeof...(rest)` 给出包里元素个数。

**fold expression（C++17）**：可用 `(sum + ...)` 之类折叠，免去手写递归（本课先学经典递归法）。

## 常见坑
- **必须给终止条件**：包递归到空时要有一个无包版本（终止函数），否则编译错误（无法 `args...` 为空时还展开）。
- **`args...` 展开位置**：在表达式里 `f(args...)` 把整个包展开；`f(args)...` 是逐个调 f。
- **每个类型都要支持操作**：本课要求 `first` 能转 int 并相加。

## 动手
打开 `exercise.cpp`，按 `// TODO` 在递归版里返回 `first + sum_all(rest...)`，然后：

```bash
python rehab.py run --lang cpp 34-templates-variadic
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/templates)
- 本节引入标准：cpp11
- 上一节：特化与偏特化
- 下一节：类模板参数推导 CTAD
