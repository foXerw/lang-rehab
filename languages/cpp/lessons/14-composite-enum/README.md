# enum / enum class

## 学习目标
- 用 `enum class`（C++11）表达一组有限的命名取值。
- 理解 enum class 的**作用域**与**类型安全**（不隐式转 int）。
- 会用 `static_cast` 在 enum 与整数间转换。

## 精读

**enum class（作用域枚举）**：枚举值被枚举类型的作用域包裹，必须带类型名；不会隐式转 int。

```cpp
enum class Color { Red, Green, Blue };
Color c = Color::Green;          // 必须 Color:: 前缀
// int n = c;                    // 编译错误：不隐式转换
int n = static_cast<int>(c);     // 1（需显式转换）
```

**配合 switch**：枚举天然适合 `switch`，编译器还能警告漏掉的分支。

```cpp
switch (c) {
    case Color::Red:   /* ... */; break;
    case Color::Green: /* ... */; break;
    case Color::Blue:  /* ... */; break;
}
```

**旧式 enum（无 class）**：枚举值泄露到外层作用域、且隐式转 int，容易冲突——现代代码优先 `enum class`。

## 常见坑
- **旧 enum 隐式转 int**：`enum { A, B }; int x = A;` 合法但易错；用 `enum class` 避免。
- **名字冲突**：旧 enum 的值在外层作用域；两个旧 enum 都有 `Red` 会冲突。enum class 不存在这问题。
- **需要 static_cast**：enum class 与 int 互转必须显式转换，别忘。

## 动手
打开 `exercise.cpp`，按 `// TODO` 用 `switch` 补完 `color_name`，然后：

```bash
python rehab.py run --lang cpp 14-composite-enum
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/classes)
- 本节引入标准：cpp11
- 上一节：class、访问控制、构造/析构
- 下一节：结构化绑定
