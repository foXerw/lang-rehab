# Track 3「复合类型」课程内容 设计文档

- 日期：2026-08-01
- 状态：设计获批，转入实现
- 范围：C++ Track 3 的 4 节课；复用既定 5 文件契约

## 1. 定位

Track 1–2 已齐（11 节）。本批做 Track 3（复合类型，4 节），沿用 5 文件契约与生产循环。批次末把这 4 条特性在 `site/cpp.html` 标 `available` + `track site` 重生成 + `catalog-check`。

## 2. 四节课

| # | 目录 / id | 标准 | 前置 | 练习题 |
|---|---|---|---|---|
| 12 | `12-composite-struct` / `cpp/composite/struct` | cpp98 | `cpp/memory/references` | `struct Point{int x;int y;};` + `int distance_sq(const Point&,const Point&)` |
| 13 | `13-composite-class-basics` / `cpp/composite/class-basics` | cpp98 | `cpp/composite/struct` | `class Counter`（ctor 给定；`increment()`/`value()` TODO；private `count_`） |
| 14 | `14-composite-enum` / `cpp/composite/enum` | cpp11 | `cpp/basics/control-flow` | `enum class Color{Red,Green,Blue};` + `std::string_view color_name(Color)`（switch） |
| 15 | `15-composite-structured-bindings` / `cpp/composite/structured-bindings` | cpp17 | `cpp/composite/struct` | `struct Result{int code;std::string msg;};` + `Result make_result(int)`；测试用 `auto [c,m]=make_result(...)` 解构 |

生产顺序 12→15（每节前置届时都已存在）。

## 3. 验证（每节）

写 5 文件 → 填 exercise → **先 `cmake -S languages/cpp -B languages/cpp/build` 显式 reconfigure**（避免新目录惰性触发的 ctest stale 竞态）→ `cmake --build --config Release` → `ctest -R "^<dir>$"` GREEN → 还原 RED → 重建 + 跑 example → 提交。

## 4. 站点同步（4 节后）

`site/cpp.html`：4 条 `data-status` planned→available。`track site` 重生成 4 个详情页。`catalog-check` 退出 0、pytest 56 全绿。提交。

## 5. 决策记录

1. 范围：Track 3 全 4 节。
2. enum 前置取 `cpp/basics/control-flow`（enum 配 switch）。
3. 生产方式：控制器直接生产 + 构建验证（provider 限流）。
