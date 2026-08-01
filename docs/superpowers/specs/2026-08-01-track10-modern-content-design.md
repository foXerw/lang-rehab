# Track 10「现代 C++ 精选」课程内容 设计文档

- 日期：2026-08-01
- 状态：设计获批，转入实现
- 范围：C++ Track 10 的 5 节课；复用既定 5 文件契约

## 1. 五节课

| # | 目录 / id | 标准 | 前置 | 练习题 |
|---|---|---|---|---|
| 48 | `48-modern-constexpr` / `cpp/modern/constexpr` | cpp14 | `cpp/memory/const` | `constexpr int factorial(int n)`：编译期计算 n! |
| 49 | `49-modern-spaceship` / `cpp/modern/spaceship` | cpp20 | `cpp/basics/arith-operators` | `struct Version{int major,minor; auto operator<=>(...) const = default;}` + `bool is_newer(v1,v2)` |
| 50 | `50-modern-modules` / `cpp/modern/modules` | cpp20 | `cpp/basics/arith-operators` | `int square(int)`（README 讲 export module 语法；exercise 可编译等价函数） |
| 51 | `51-modern-rewrite` / `cpp/modern/rewrite` | cpp20 | `cpp/modern/modules` | `template<std::ranges::range R> int sum_positives(const R&)` 用 views::filter |
| 52 | `52-modern-cpp23` / `cpp/modern/cpp23` | cpp23 | `cpp/modern/modules` | `optional<string> greet(bool)`（README 讲 expected/print/deducing-this；exercise 用 optional 作前身） |

## 2. modules / cpp23 策略

- modules (50)：当前 CMakeLists 不支持 C++20 模块构建。README 完整讲解 `export module`/`import` 语法与优势；exercise/example 用等价普通函数编译。README 明确标注"实际构建需模块 CMake 支持"。
- cpp23 (52)：MSVC /std:c++20 不提供 std::expected/print/deducing-this。README 完整讲解这三者；exercise 用 std::optional（expected 的前身）做可编译的等价练习。

## 3. 验证（每节）

写 5 文件 → 填 exercise → 先 `cmake -S languages/cpp -B languages/cpp/build` 显式 reconfigure → `cmake --build --config Release` → `ctest -R "^<dir>$"` GREEN → 还原 RED → 重建 + 跑 example → 提交。

## 4. 站点同步（5 节后）

`site/cpp.html`：5 条 `data-status` planned→available。`track site` 重生成。`catalog-check` 退出 0、pytest 56 全绿。提交。

## 5. 决策记录

1. 范围：Track 10 全 5 节。
2. modules/cpp23 用"概念 + 等价练习"策略（可构建性优先）。
3. 生产方式：控制器直接生产 + 构建验证。
