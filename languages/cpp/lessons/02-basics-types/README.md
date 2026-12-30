# 基本类型与 auto

## 学习目标
- 认识 `int`、`double` 等基本算术类型。
- 学会用 `auto` 让编译器推导变量类型（C++11）。

## 精读
```cpp
int a = 3;          // 整数
double b = 1.5;     // 浮点
auto sum = a + 2;   // auto 推导为 int
auto avg = (a + 4.0) / 2;  // auto 推导为 double
```
`auto` 由右侧初始值推导类型，能减少重复、避免写错类型。

## 动手
在 `exercise.cpp` 完成 `add(a, b)`，然后：
```bash
python rehab.py run --lang cpp 02-basics-types
```

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/basic)
- 本节引入标准：cpp11
- 上一节：Hello, World 与 main
- 下一节：控制流 if/for/while/range-for
