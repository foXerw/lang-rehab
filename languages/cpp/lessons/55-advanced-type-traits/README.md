# type traits

## 学习目标
- 用 `<type_traits>` 在编译期查询类型属性（`is_integral`、`is_same`…）。
- 用类型变换（`remove_const`、`add_pointer`…）做编译期类型操作。

## 精读

**查询类 traits**：返回 `bool`（或 `_v` 变量模板），编译期可判。

```cpp
#include <type_traits>

std::is_same_v<int, int>;           // true
std::is_integral_v<int>;            // true
std::is_floating_point_v<double>;   // true
std::is_pointer_v<int*>;            // true
```

**变换类 traits**：输入一个类型，输出一个变体。

```cpp
std::remove_const_t<const int>;     // int（去掉 const）
std::add_pointer_t<int>;            // int*
std::decay_t<int[5>;                // int*（数组退化为指针）
```

**配合 `static_assert` / `if constexpr`**：在编译期做类型检查与分支。

## 常见坑
- **`_v` 是 C++17 简写**：`is_same_v<A,B>` 等价于 `is_same<A,B>::value`。本仓库 C++20，`_v` 可用。
- **变换不修改原类型**：`remove_const_t<const int>` 返回一个新类型 `int`；原 `const int` 不变。
- **traits 是编译期的**：零运行开销——它们只影响编译，不产生运行时代码。

## 动手
打开 `exercise.cpp`，按 `// TODO` 用 `is_same_v` 判断 T 是否为 int，然后：

```bash
python rehab.py run --lang cpp 55-advanced-type-traits
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language)
- 本节引入标准：cpp11
- 上一节：SFINAE 与 if constexpr
- 下一节：未定义行为 (UB) 与常见坑
