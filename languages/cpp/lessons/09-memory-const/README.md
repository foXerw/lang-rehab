# const 与 constexpr

## 学习目标
- 用 `const` 声明"不可改"的对象，建立 const 正确性。
- 区分 `const T*`（指向常量）与 `T* const`（常量指针）。
- 用 `constexpr` 表达编译期可求值的计算。

## 精读

**const 变量**：初始化后不可修改。编译器据此优化并拦截误写。

```cpp
const int c = 10;
// c = 20;   // 编译错误
```

**const T*  vs  T* const**（口诀："const 在 * 左边修饰值，右边修饰指针"）：

```cpp
int x = 1, y = 2;
const int* p1 = &x;   // 指向 const int：不能 *p1=.. ，但可 p1=&y
int* const p2 = &x;   // const 指针：可 *p2=.. ，但不能 p2=&y
```

**constexpr**：标注"可在编译期求值"的变量或函数。cpp11 的 constexpr 函数须为单条 `return`。

```cpp
constexpr int square(int x) { return x * x; }
constexpr int s = square(5);   // 编译期算出 25
```

**const 正确性**：不修改的形参用 `const`（`const T&`、`const T*`），让接口承诺"只读"，调用方敢传常量。

## 常见坑
- **`const T*` 与 `T* const` 混淆**：读声明时从右往左读，或记住"`*` 左边的 const 管值、右边的管指针"。
- **constexpr 的限制**：cpp11 constexpr 函数只能单 `return`；需要循环/分支的编译期计算要 cpp14 起。
- **const 会传播**：通过 `const` 对象只能调 `const` 成员函数（后续 OOP track 详谈）；const 正确性一旦在链路中断裂，常量就传不进去。

## 动手
打开 `exercise.cpp`，按 `// TODO` 补完 `square`（返回 `x*x`）和 `sum_range`（用 `const int*` 只读遍历），然后：

```bash
python rehab.py run --lang cpp 09-memory-const
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/memory)
- 本节引入标准：cpp11
- 上一节：引用 (lvalue ref)
- 下一节：动态内存 new/delete
