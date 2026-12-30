# 工具链: CMake/clang-tidy/sanitizers/gdb

## 学习目标
- 了解 C++ 工程的工具链：构建（CMake）、静态分析（clang-tidy）、动态检测（sanitizers）、调试（gdb/LLDB）。

## 精读

### CMake（构建系统）

跨平台构建配置。本项目用它配置编译器、标准、依赖：

```cmake
cmake_minimum_required(VERSION 3.20)
project(my_app CXX)
set(CMAKE_CXX_STANDARD 20)
add_executable(my_app main.cpp)
```

### Sanitizers（动态 UB 检测）

编译时加 `-fsanitize=`，运行时检测 UB：

| Sanitizer | 检测 |
|---|---|
| `-fsanitize=address` | 越界、use-after-free、泄漏 |
| `-fsanitize=undefined` | 有符号溢出、空指针、除零 |
| `-fsanitize=thread` | 数据竞争 |

### clang-tidy（静态分析）

不需要运行就能检查代码风格、bug、现代化（"用 `nullptr` 替代 `NULL`"、"用 `override`"）。

### gdb / LLDB（调试器）

断点、单步、查看变量、栈回溯。

## 常见坑
- **Sanitizers 有开销**：AddressSanitizer 约 2x 内存 + 减速；只在 Debug/测试时开。
- **Release 优化掩盖 UB**：Debug 能跑但 Release 崩溃 → 多半是 UB；用 sanitizers 抓。
- **工具链是"安全网"**：它们不替代正确的编码习惯，但能帮你抓遗漏。

## 动手
打开 `exercise.cpp`，按 `// TODO` 补完 `safe_divide`（除零保护），然后：

```bash
python rehab.py run --lang cpp 57-advanced-toolchain
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language)
- 本节引入标准：n/a
- 上一节：未定义行为 (UB) 与常见坑
- 下一节：编译模型 / ODR / 头文件
