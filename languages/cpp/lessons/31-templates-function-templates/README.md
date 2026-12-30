# 函数模板

## 学习目标
- 用**函数模板**写一份"对任意合适类型通用"的代码。
- 理解模板参数 `T`、实例化、隐式推导。

## 精读

**模板**：用 `template <typename T>` 把类型参数化。调用时编译器按实参类型生成一份具体函数（实例化）。

```cpp
template <typename T>
T max_of(const T& a, const T& b) {
    return a < b ? b : a;
}
max_of(2, 3);                 // 生成 max_of<int>，返回 3
max_of(1.5, 2.5);            // 生成 max_of<double>，返回 2.5
max_of(std::string("a"), std::string("b"));   // 生成 max_of<std::string>，返回 "b"
```

只要 `T` 支持 `<`，就能用——一份代码、多种类型。

**隐式推导**：调用 `max_of(2,3)` 时 `T` 由实参（`int`）推导出，无需写 `max_of<int>(2,3)`。两个实参类型须一致（否则需显式指定或转换）。

## 常见坑
- **模板须在使用处可见**：模板定义一般放头文件（本课 `exercise.cpp` 被 `test.cpp` include，天然满足）。`.cpp` 里定义、别处用会链接不到。
- **类型不支持所需操作**：`T` 不支持 `<` 时，实例化该类型才报编译错。
- **推导不出/二义**：`max_of(1, 2.0)` 中 `T` 推不出单一类型 → 显式 `max_of<double>(1, 2.0)` 或转换。

## 动手
打开 `exercise.cpp`，按 `// TODO` 补完 `max_of`（用 `<` 比较返回较大者），然后：

```bash
python rehab.py run --lang cpp 31-templates-function-templates
```

测试变绿即掌握（同一模板对 int/double/string 都成立）。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/templates)
- 本节引入标准：cpp98
- 下一节：类模板
