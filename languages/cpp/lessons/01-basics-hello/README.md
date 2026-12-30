# Hello, World 与 main

## 学习目标
- 理解一个 C++ 程序的入口：`int main()`。
- 理解返回值 0 表示"正常结束"。
- 会用 `std::cout` 输出文本。

## 精读
最小的 C++ 程序：
```cpp
int main() { return 0; }
```
`main` 是程序入口，返回 `int`；约定 `0` 表示成功。

输出文本用标准库的 `std::cout`（需要 `#include <iostream>`）：
```cpp
#include <iostream>
int main() {
    std::cout << "Hello, World!\n";
    return 0;
}
```

## 常见坑
- 忘记 `return 0;`：`main` 里可以省略（编译器隐式返回 0），但其他函数不行。
- `<<` 是"插入运算符"，把右边塞进左边的流。

## 动手
打开 `exercise.cpp`，按 `// TODO` 提示完成 `meaning_of_life()`，然后：
```bash
python rehab.py run --lang cpp 01-basics-hello
```
通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/basic)
- 本节引入标准：cpp98
- 下一节：基本类型与 auto
