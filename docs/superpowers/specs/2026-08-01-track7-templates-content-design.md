# Track 7「模板」课程内容 设计文档

- 日期：2026-08-01
- 状态：设计获批，转入实现
- 范围：C++ Track 7 的 6 节课；复用既定 5 文件契约

## 1. 六节课

| # | 目录 / id | 标准 | 前置 | 练习题 |
|---|---|---|---|---|
| 31 | `31-templates-function-templates` / `cpp/templates/function-templates` | cpp98 | `cpp/basics/functions` | `template<typename T> T max_of(const T&, const T&)` 返回较大者；测试 int/double/string |
| 32 | `32-templates-class-templates` / `cpp/templates/class-templates` | cpp98 | `cpp/templates/function-templates` | `template<typename T> class Box`：ctor 存值、`T get() const`；测试 `Box<int>`/`Box<std::string>` |
| 33 | `33-templates-specialization` / `cpp/templates/specialization` | cpp98 | `cpp/templates/class-templates` | `template<typename T> struct TypeName{static name(){"generic";}}` + 全特化 `int`→"int"、`double`→"double" |
| 34 | `34-templates-variadic` / `cpp/templates/variadic` | cpp11 | `cpp/templates/class-templates` | 递归可变参数：`int sum_all()`→0 终止 + `template<T,Rest...> int sum_all(T,Rest...)`→first+sum_all(rest...) |
| 35 | `35-templates-ctad` / `cpp/templates/ctad` | cpp17 | `cpp/templates/class-templates` | `template<A,B> struct Pair{A first;B second;Pair(A,B);}` + `template<A,B> Pair<A,B> make_pair_t(A,B)`；测试也用 `Pair q(1,2.5)`（CTAD） |
| 36 | `36-templates-concepts` / `cpp/templates/concepts` | cpp20 | `cpp/templates/variadic` | `template<std::integral T> T doubled(T)` 返回 x+x |

生产顺序 31→36（依赖满足）。

## 2. 关键点（模板易踩）

- 31/32：模板定义须在被用处可见（本课 test.cpp `#include "exercise.cpp"`，天然满足）；占位用 `T{}`（默认值，稳健 RED）。
- 33：全特化签名须与主模板匹配；函数模板不能偏特化（本课用类模板特化）。
- 34：参数包递归 + 终止函数；`sizeof...(args)` 可取个数。cpp17 有 fold expression（提及）。
- 35：CTAD 是**使用点**特性（`Pair q(1,2.5)` 推导出 `Pair<int,double>`），靠隐式推导指南。
- 36：`std::integral`（`<concepts>`）约束 T 为整数类型；错误信息比 SFINAE 友好。

## 3. 验证（每节）

写 5 文件 → 填 exercise → 先 `cmake -S languages/cpp -B languages/cpp/build` 显式 reconfigure → `cmake --build --config Release` → `ctest -R "^<dir>$"` GREEN → 还原 RED → 重建 + 跑 example → 提交。
**填好 exercise 后 ctest 仍 FAIL 即真 bug（模板错误多在编译期，编译不过即暴露）。**

## 4. 站点同步（6 节后）

`site/cpp.html`：6 条 `data-status` planned→available。`track site` 重生成 6 个详情页。`catalog-check` 退出 0、pytest 56 全绿。提交。

## 5. 决策记录

1. 范围：Track 7 全 6 节（模板）。
2. function-templates 前置 `cpp/basics/functions`。
3. 生产方式：控制器直接生产 + 构建验证。
