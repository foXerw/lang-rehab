# 重载与 name lookup

## 学习目标
- 用**函数重载**：同名函数、参数不同，编译器按实参选最合适的。
- 理解 name lookup 与重载决议，识别二义性。

## 精读

**重载**：同一作用域内，函数名相同但**参数列表（数量/类型）不同**，即为重载。

```cpp
int max_of(int a, int b);
double max_of(double a, double b);     // 与上一个构成重载
max_of(2, 3);        // 选 int 版本
max_of(2.5, 1.5);    // 选 double 版本
```

**重载决议**：编译器对每个候选按"实参→形参"的转换代价排序，选唯一最佳匹配。

**返回类型不参与重载**：仅返回类型不同、参数相同，不构成重载（编译错误）。

## 常见坑
- **二义性**：实参到多个候选的转换代价相同（如 `f(long)` 与 `f(double)`，传 `int` 两者都是"标准转换"，并列最优）→ 编译器报歧义。对策：显式转换实参，或新增精确重载。
- **返回类型不算重载**：`int f(int)` 与 `double f(int)` 不能并存。
- **重载 vs 重写**：重载是同作用域同名；派生类同名函数会**隐藏**基类重载（OOP track 详谈）。

## 动手
打开 `exercise.cpp`，按 `// TODO` 补完 `int` 与 `double` 两个 `max_of` 重载，然后：

```bash
python rehab.py run --lang cpp 16-funcs-overloading
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/functions)
- 本节引入标准：cpp98
- 下一节：函数指针与 std::function
