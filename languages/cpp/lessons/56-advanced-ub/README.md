# 未定义行为 (UB) 与常见坑

## 学习目标
- 识别 C++ 中最常见的**未定义行为（UB）**。
- 学会在代码中主动避免 UB。

## 精读

**UB**：标准未规定的行为——编译器可以假设它不发生，实际可能崩溃、给出错误结果、或"碰巧正常"（不可依赖）。

| UB 类型 | 示例 | 后果 |
|---|---|---|
| 空指针解引用 | `*nullptr` | 崩溃 / 随机行为 |
| 数组越界 | `int a[3]; a[10];` | 覆盖内存 / 崩溃 |
| 有符号溢出 | `INT_MAX + 1` | 包绕 / 错误优化 |
| 悬空引用/指针 | 返回局部引用 | 随机值 / 崩溃 |
| 未初始化读取 | `int x; use(x);` | 随机值 |

**避免 UB 的手段**：
- 空指针：使用前判空。
- 越界：检查 `n` / 用 `.at()`。
- 溢出：提前判断 / 用更大类型。
- 生命周期：RAII / 智能指针。

## 常见坑
- **"在我机器上能跑"≠ 正确**：UB 的表现因编译器/优化级别而异；Debug 能跑 Release 崩溃是经典 UB 症状。
- **编译器假设 UB 不发生**：优化器可能利用"UB 不发生"做激进假设，导致非直觉行为。
- **sanitizers 帮你抓 UB**：`-fsanitize=address,undefined`（下一节 toolchain 详谈）。

## 动手
打开 `exercise.cpp`，按 `// TODO` 补完 `safe_middle`（加空指针/越界保护），然后：

```bash
python rehab.py run --lang cpp 56-advanced-ub
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language)
- 本节引入标准：cpp98
- 上一节：type traits
- 下一节：工具链: CMake/clang-tidy/sanitizers/gdb
