# Track 11「进阶与工程」课程内容 设计文档

- 日期：2026-08-01
- 状态：设计获批，转入实现
- 范围：C++ Track 11 的 6 节课（最终 track）；复用既定 5 文件契约

## 1. 六节课

| # | 目录 / id | 标准 | 前置 | 练习题 |
|---|---|---|---|---|
| 53 | `53-advanced-type-deduction` / `cpp/advanced/type-deduction` | cpp11 | `cpp/templates/function-templates` | `template<A,B> auto add(A,B) -> decltype(a+b)` |
| 54 | `54-advanced-sfinae` / `cpp/advanced/sfinae` | cpp17 | `cpp/advanced/type-deduction` | `template<T> string describe()` 用 `if constexpr (is_integral_v<T>)` |
| 55 | `55-advanced-type-traits` / `cpp/advanced/type-traits` | cpp11 | `cpp/advanced/sfinae` | `template<T> bool is_int()` 用 `is_same_v<T,int>` |
| 56 | `56-advanced-ub` / `cpp/advanced/ub` | cpp98 | `cpp/templates/function-templates` | `int safe_middle(const int*, int)` 空/越界保护 |
| 57 | `57-advanced-toolchain` / `cpp/advanced/toolchain` | n/a | `cpp/templates/function-templates` | `int safe_divide(int,int)` 除零保护（README 讲 toolchain） |
| 58 | `58-advanced-compilation-model` / `cpp/advanced/compilation-model` | cpp98 | `cpp/templates/function-templates` | `inline int computed_value()` 返回 42（README 讲 TU/ODR/链接） |

## 2. 策略

53-55：真实模板/特性练习。56-58：可编译函数 + README 讲概念。

## 3. 验证（每节）

写 5 文件 → 填 exercise → reconfigure → build → ctest GREEN → 还原 RED → 重建 + example → 提交。

## 4. 站点同步（6 节后）

`site/cpp.html`：6 条 available。`track site` 重生成。`catalog-check` 退出 0。**全部 58 节完成！**
