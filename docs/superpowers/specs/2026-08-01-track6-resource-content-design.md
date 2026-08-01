# Track 6「资源与移动语义」课程内容 设计文档

- 日期：2026-08-01
- 状态：设计获批，转入实现
- 范围：C++ Track 6 的 6 节课；复用既定 5 文件契约

## 1. 六节课

| # | 目录 / id | 标准 | 前置 | 练习题 |
|---|---|---|---|---|
| 25 | `25-resource-raii` / `cpp/resource/raii` | cpp98 | `cpp/composite/class-basics` | `class Tracker`：static `live_` 计数；ctor `++live_`、dtor `--live_`、`static int live()`；测试块内 2、出块归 0 |
| 26 | `26-resource-move` / `cpp/resource/move` | cpp11 | `cpp/memory/references` | `class Buffer`（`int* data_`+`size_`，普通 ctor `new[]`、dtor `delete[]`）；move ctor 窃取 data_+size_、源置空；`int size() const` |
| 27 | `27-resource-perfect-forwarding` / `cpp/resource/perfect-forwarding` | cpp11 | `cpp/resource/move` | `int target(const int&)`→1 / `int target(int&&)`→2；`template<class T> int forward_to_target(T&&)` 用 `std::forward<T>` 转发 |
| 28 | `28-resource-smart-pointers` / `cpp/resource/smart-pointers` | cpp11 | `cpp/resource/raii` | `std::unique_ptr<int> make_owner(int v)` 用 `std::make_unique<int>(v)` |
| 29 | `29-resource-exceptions` / `cpp/resource/exceptions` | cpp98 | `cpp/resource/raii` | `int double_or_throw(int n)`：n<0 抛 `std::invalid_argument`；否则返回 n*2 |
| 30 | `30-resource-rule-of-5` / `cpp/resource/rule-of-5` | cpp11 | `cpp/resource/move` | `class Owner`（`int* p_`、ctor `new`、dtor `delete`、拷贝/赋值 `=delete`）；move ctor 窃取 p_、源置 nullptr；`int value() const` |

生产顺序 25→30（依赖满足）。

## 2. 关键点（易踩）

- 25：RAII 的核心是"ctor 获取、dtor 释放、栈对象出作用域自动调用 dtor"——用 static 计数直观验证。
- 26/30：move ctor 必须 `noexcept`（vector 扩容等依赖）；移动后源对象"有效但未指定"（这里约定为空/0）。
- 27：万能引用 `T&&` 不是右值引用；`std::forward<T>` 按实参值类别转发。
- 29：用 doctest 的 `CHECK_THROWS_AS(expr, std::invalid_argument)` 验证抛出。
- 30：rule of 5——有自定义 dtor 管资源时，通常需要自定义拷贝/移动（或 `=delete`）；现代首选 rule of 0（用 RAII 成员）。

## 3. 验证（每节）

写 5 文件 → 填 exercise → 先 `cmake -S languages/cpp -B languages/cpp/build` 显式 reconfigure → `cmake --build --config Release` → `ctest -R "^<dir>$"` GREEN → 还原 RED → 重建 + 跑 example → 提交。
**填好 exercise 后 ctest 仍 FAIL 即真 bug，须查。**

## 4. 站点同步（6 节后）

`site/cpp.html`：6 条 `data-status` planned→available。`track site` 重生成 6 个详情页。`catalog-check` 退出 0、pytest 56 全绿。提交。

## 5. 决策记录

1. 范围：Track 6 全 6 节。
2. raii 前置取 `cpp/composite/class-basics`（ctor/dtor 基础）。
3. 生产方式：控制器直接生产 + 构建验证。
