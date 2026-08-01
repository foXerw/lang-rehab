# Track 8「标准库」课程内容 设计文档

- 日期：2026-08-01
- 状态：设计获批，转入实现
- 范围：C++ Track 8 的 6 节课；复用既定 5 文件契约

## 1. 六节课

| # | 目录 / id | 标准 | 前置 | 练习题 |
|---|---|---|---|---|
| 37 | `37-stdlib-containers` / `cpp/stdlib/containers` | cpp98 | `cpp/basics/scope-lifetime` | `int sum_vector(const std::vector<int>& v)`：累加；空返回 0 |
| 38 | `38-stdlib-iterators` / `cpp/stdlib/iterators` | cpp98 | `cpp/stdlib/containers` | `template<typename Iter, typename T> int count_eq(Iter first, Iter last, const T& value)`：统计等于 value 的个数 |
| 39 | `39-stdlib-algorithms` / `cpp/stdlib/algorithms` | cpp98 | `cpp/stdlib/iterators` | `int max_in(const std::vector<int>&)`：用 `std::max_element`；空返回 0 |
| 40 | `40-stdlib-ranges` / `cpp/stdlib/ranges` | cpp20 | `cpp/stdlib/algorithms` | `int count_evens(const std::vector<int>&)`：用 `v \| std::views::filter(...)` 计偶数个数 |
| 41 | `41-stdlib-optional-variant` / `cpp/stdlib/optional-variant` | cpp17 | `cpp/composite/class-basics` | `std::optional<int> double_if_positive(int n)`：n>0 返回 n*2，否则 `nullopt` |
| 42 | `42-stdlib-string-regex` / `cpp/stdlib/string-regex` | cpp11 | `cpp/memory/string-view` | `bool is_digits(const std::string&)`：用 `std::regex_match` 匹配 `^[0-9]+$` |

生产顺序 37→42（依赖满足）。

## 2. 关键点

- 37：`std::vector`、`push_back`、`size()`、range-for 遍历。
- 38：迭代器区间 `[first, last)`、`begin()/end()`、模板参数 Iter。
- 39：`#include <algorithm>`；`max_element` 返回迭代器，需解引用；空区间用判断保护。
- 40：`#include <ranges>`；`views::filter` 接 lambda 谓词；管道 `|` 组合视图；视图惰性、不拷贝数据。
- 41：`#include <optional>`；`has_value()`/`value()`/`value_or()`/`nullopt`。
- 42：`#include <regex>`；`regex_match` 全串匹配；空串因 `+` 不匹配。

## 3. 验证（每节）

写 5 文件 → 填 exercise → 先 `cmake -S languages/cpp -B languages/cpp/build` 显式 reconfigure → `cmake --build --config Release` → `ctest -R "^<dir>$"` GREEN → 还原 RED → 重建 + 跑 example → 提交。

## 4. 站点同步（6 节后）

`site/cpp.html`：6 条 `data-status` planned→available。`track site` 重生成。`catalog-check` 退出 0、pytest 56 全绿。提交。

## 5. 决策记录

1. 范围：Track 8 全 6 节（标准库）。
2. containers 前置 `cpp/basics/scope-lifetime`。
3. 生产方式：控制器直接生产 + 构建验证。
