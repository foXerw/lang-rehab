# 编译模型 / ODR / 头文件

## 学习目标
- 理解 C++ 的**编译模型**：预处理 → 编译（翻译单元）→ 链接。
- 理解 **ODR**（一次定义规则）与 `inline` 的角色。
- 理解头文件包含、include guard、前向声明。

## 精读

### 编译三步

1. **预处理**：展开 `#include`（把头文件文本插入）、展开宏。
2. **编译**：每个 `.cpp`（**翻译单元 TU**）独立编译为一个目标文件（`.o`/`.obj`）。
3. **链接**：合并所有目标文件 + 库 → 可执行文件；解析跨 TU 的符号引用。

### ODR（一次定义规则）

每个非 inline 函数 / 非 inline 变量在整个程序中**只能定义一次**。违反 → 链接错误（重复定义）。

`inline` 放松了 ODR：允许多个翻译单元各有一份**完全相同**的定义，链接器去重。

### 头文件与 include guard

```cpp
// math.h
#pragma once            // 或 #ifndef MATH_H / #define MATH_H / #endif
inline int square(int x) { return x * x; }   // inline：多 TU 包含不违反 ODR
int add(int, int);                              // 声明（定义在 .cpp）
```

### 链接性

- **外部链接**（默认）：跨 TU 可见，其他 TU 能链接到。
- **内部链接**（`static`/匿名 namespace）：仅在当前 TU 可见。
- **无链接**：局部变量。

## 常见坑
- **头文件里定义非 inline 函数 → 重复定义**：多个 TU 包含该头文件时链接器报错。放声明在 `.h`、定义在 `.cpp`，或用 `inline`。
- **模板不受 ODR 限制**：模板定义通常在头文件中（编译器按需实例化，链接器自动去重）。
- **`#include` 是文本展开**：循环包含需用 include guard 防止。

## 动手
打开 `exercise.cpp`，按 `// TODO` 让 `computed_value` 返回 42（`inline` 让它可安全放在头文件），然后：

```bash
python rehab.py run --lang cpp 58-advanced-compilation-model
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。**恭喜——这是 58 节课程的最后一节！** 🎉

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language)
- 本节引入标准：cpp98
- 上一节：工具链: CMake/clang-tidy/sanitizers/gdb
