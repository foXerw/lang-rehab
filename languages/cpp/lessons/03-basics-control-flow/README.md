# 控制流 if/for/while/range-for

## 学习目标
- 会用 `if/else`、`switch` 做分支。
- 会用 `for`、`while`、`do-while` 写循环。
- 会用 C++11 的 range-for，配合 `const auto&` 遍历容器。
- 懂 `break`/`continue` 与三元运算符 `?:`。

## 精读
分支：`if/else if/else` 按条件选路径：
```cpp
std::string sign_label(int n) {
    if (n > 0) return "positive";
    else if (n < 0) return "negative";
    else return "zero";
}
```

`switch` 适合对一个整型值分情况，**每个 `case` 末尾要写 `break`**：
```cpp
switch (code) {
    case 1: std::cout << "one\n"; break;
    case 2: std::cout << "two\n"; break;
    default: std::cout << "other\n"; break;
}
```

循环：`for` 最适合"已知次数"的累加：
```cpp
int sum_to(int n) {
    int s = 0;
    for (int i = 1; i <= n; ++i) s += i;
    return s;
}
```
`while (cond) { ... }` 先判后跑；`do { ... } while (cond);` 先跑后判，至少执行一次。
`break` 立即跳出循环，`continue` 跳过本次余下语句进入下一轮。

range-for（C++11）遍历容器，用 `const auto&` 避免拷贝：
```cpp
for (const auto& x : std::vector<int>{1, 2, 3}) {
    std::cout << x << " ";
}
```

三元运算符 `cond ? a : b` 是"行内 if"，适合二选一赋值：
```cpp
int abs_n = (n >= 0) ? n : -n;
```

## 常见坑
- **悬空 else**：`else` 总是绑定最近的、未配对的 `if`。多层嵌套时一律加花括号，避免误判。
- **switch 漏 break**：忘写 `break` 会"贯穿"（fall-through）到下一个 `case`，几乎都是 bug。
- **range-for 按值拷贝**：写 `for (auto x : v)` 会逐个拷贝元素；用 `const auto&` 只读引用更省。

## 动手
打开 `exercise.cpp`，按 `// TODO` 补完 `sign_label` 与 `sum_to` 两个函数，然后：
```bash
python rehab.py run --lang cpp 03-basics-control-flow
```
通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/basic)
- 本节引入标准：cpp11
- 上一节：基本类型与 auto
- 下一节：函数、参数传递、默认参数
