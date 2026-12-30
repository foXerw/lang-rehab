# 类模板参数推导 CTAD

## 学习目标
- 用 **CTAD**（Class Template Argument Deduction，C++17）省去手写 `<T>`——从构造实参自动推导模板参数。

## 精读

**CTAD**：当你写 `Pair p(1, 2.5)`（不带 `<int,double>`）时，编译器根据构造函数的实参类型推导出模板参数，等价于 `Pair<int,double> p(1, 2.5)`。

```cpp
template <typename A, typename B>
struct Pair {
    A first;
    B second;
    Pair(A a, B b) : first(a), second(b) {}
};

Pair p(1, 2.5);                 // CTAD → Pair<int,double>
Pair q(std::string("x"), 3);    // CTAD → Pair<std::string,int>
```

**推导指南（deduction guide）**：编译器从构造函数自动生成隐式指南；少数情况需手写指南指导推导。

## 常见坑
- **并非总能推导**：推导不了的构造模式（如多构造函数冲突）可能需要显式指南或写 `<T>`。
- **C++17 前**：必须写全 `Pair<int,double>`；CTAD 是 C++17 才有。
- **推导出的类型未必是你想要的**：`Pair(1, 2.5)` 推成 `Pair<int,double>`（不提升 int→double）；想要统一类型得显式指定或转换。

## 动手
打开 `exercise.cpp`，按 `// TODO` 用 CTAD 写 `Pair p(1, 2.5);` 并返回 `p.second`，然后：

```bash
python rehab.py run --lang cpp 35-templates-ctad
```

测试变绿即掌握（`Pair p(1, 2.5)` 无需手写模板参数）。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/templates)
- 本节引入标准：cpp17
- 上一节：可变参数模板
- 下一节：concepts 与约束
