# Track 4「函数进阶」课程内容 设计文档

- 日期：2026-08-01
- 状态：设计获批，转入实现
- 范围：C++ Track 4 的 4 节课；复用既定 5 文件契约

## 1. 四节课

| # | 目录 / id | 标准 | 前置 | 练习题 |
|---|---|---|---|---|
| 16 | `16-funcs-overloading` / `cpp/funcs/overloading` | cpp98 | `cpp/basics/functions` | `int max_of(int,int)` + `double max_of(double,double)` 重载 |
| 17 | `17-funcs-function-pointers` / `cpp/funcs/function-pointers` | cpp98 | `cpp/funcs/overloading` | 给定 `int dbl(int)`；写 `int apply(int (*f)(int), int x)` 返回 `f(x)` |
| 18 | `18-funcs-lambda` / `cpp/funcs/lambda` | cpp11 | `cpp/funcs/function-pointers` | `std::function<int(int)> adder(int n)` 返回按值捕获 n 的 lambda `[n](int x){return x+n;}` |
| 19 | `19-funcs-generic-lambda` / `cpp/funcs/generic-lambda` | cpp14 | `cpp/funcs/lambda` | `auto make_adder()` 返回泛型 lambda `[](auto a,auto b){return a+b;}`；测试传 int/double/std::string |

生产顺序 16→19（线性依赖链，每节前置届时都已存在）。

## 2. 关键 RED 占位（确保编译）

- 18 lambda：RED 占位 `return [](int){ return 0; };`（dummy lambda，转空行为）。
- 19 generic-lambda：RED 占位 `return [](auto a, auto b){ return a; };`（泛型但只返回 a，对 int/double/string 均编译、值皆错）——务必泛型，否则 string 测试用例编译失败。

## 3. 验证（每节）

写 5 文件 → 填 exercise → **先 `cmake -S languages/cpp -B languages/cpp/build` 显式 reconfigure** → `cmake --build --config Release` → `ctest -R "^<dir>$"` GREEN → 还原 RED → 重建 + 跑 example → 提交。

## 4. 站点同步（4 节后）

`site/cpp.html`：4 条 `data-status` planned→available。`track site` 重生成 4 个详情页。`catalog-check` 退出 0、pytest 56 全绿。提交。

## 5. 决策记录

1. 范围：Track 4 全 4 节。
2. overloading 前置取 `cpp/basics/functions`。
3. 18/19 的 RED 占位须保持编译（尤其 19 的泛型占位）。
4. 生产方式：控制器直接生产 + 构建验证。
