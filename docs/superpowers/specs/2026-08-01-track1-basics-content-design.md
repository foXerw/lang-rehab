# Track 1「基础」剩余 4 节课程内容 设计文档

- 日期：2026-08-01
- 状态：已通过头脑风暴，待用户复核 → 转入实现规划
- 仓库：<https://github.com/foXerw/lang-rehab>
- 范围：补齐 C++ Track 1（基础）的 4 节课；非全 56 节

---

## 1. 背景与定位

课程契约（5 文件）与风格已在 `01-basics-hello`、`02-basics-types` 定型；站点详情页机制（`track site` 从 README 渲染）已就绪。本 spec 是**内容生产**：按既定契约把 Track 1 剩余 4 节做出来，每节可编译、测试可验证、exercise 以 RED 交付，并让对应详情页从 stub 变深。

一句话：**生产 Track 1 的 control-flow / functions / scope-lifetime / arith-operators 四节课（各 5 文件），构建+测试验证，更新站点。**

## 2. 目标与非目标

### 目标
1. 4 节课，各 5 文件（`meta.toml`/`README.md`/`example.cpp`/`exercise.cpp`/`test.cpp`），符合既定契约。
2. 每节 `example.cpp` 能编译；`test.cpp` 在 exercise 按 example 填好后**通过**（GREEN）；shipped 时 exercise 带 TODO（RED）。
3. `meta.toml` 的 `id`/`track`/`order`/`prerequisites`/`introduced` 与 `docs/roadmap.md` 一致。
4. 站点同步：`site/cpp.html` 把这 4 条 `data-status` 改 `available`；重跑 `track site` 生成 4 个深度详情页；`catalog-check` 退出 0。

### 非目标
- 其余 7 个 track（52 节）——后续批次。
- CI 接入。
- 改课程契约或 CMakeLists（GLOB 自动发现新目录，无需改）。

## 3. 四节课

| # | 目录 | id | 标准 | 前置 | order | 教什么 | exercise（可测） | README 常见坑 |
|---|---|---|---|---|---|---|---|---|
| 03 | `03-basics-control-flow` | `cpp/basics/control-flow` | cpp11 | `cpp/basics/types` | 3 | if/else、switch、for/while/do-while、range-for、break/continue、`?:` | `std::string sign_label(int n)`→"positive"/"negative"/"zero"；`int sum_to(int n)`→1+…+n | 悬空 else、switch 漏 break、range-for 应用 `const auto&` |
| 04 | `04-basics-functions` | `cpp/basics/functions` | cpp98 | `cpp/basics/control-flow` | 4 | 声明/定义、值传递 vs 引用、默认实参、重载 | `int add(int,int)`；`void triple(int&)`；`std::string greet(const std::string&, const std::string&="Hello")` | 按值不修改原对象、临时量不能绑非 const 引用、默认参数位置 |
| 05 | `05-basics-scope-lifetime` | `cpp/basics/scope-lifetime` | cpp98 | `cpp/basics/functions` | 5 | 块作用域、名字隐藏、static 局部、对象生命周期、RAII 引子 | `int next_id()` 用 static 局部计数器→1,2,3… | 返回局部引用/指针悬空、static 初始化时机 |
| 06 | `06-basics-arith-operators` | `cpp/basics/arith-operators` | cpp98 | `cpp/basics/types` | 6 | 算术/关系/逻辑/位运算、复合赋值、`++i`/`i++`、优先级与求值顺序 | `bool is_even(int)`；`int clamp(int x,int lo,int hi)` | 整数除法截断、有符号溢出是 UB、`a&b==c` 优先级（`==` 高于 `&`） |

生产顺序 = 目录号 03→04→05→06（每节前置届时均已存在）。

## 4. 课程契约（与 hello/types 一致）

- `meta.toml`：`id`/`title`/`track="basics"`/`order`/`prerequisites`/`introduced`/`objective`/`tags`。
- `README.md`：学习目标 / 精读 / 常见坑 / 动手（`track run --lang cpp <dir>`）。
- `example.cpp`：完整可运行参考（含 `main`，密集中文注释）。
- `exercise.cpp`：练习骨架，函数签名固定，体为 `// TODO` + 占位返回（RED）。
- `test.cpp`：`#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN` + `#include "doctest.h"` + `#include "exercise.cpp"` + `TEST_CASE`/`CHECK` 断言上表行为。
- 约束：目录名仅 `[0-9A-Za-z-]`（作 ctest `-R` 模式）；`id` 全局唯一稳定。

## 5. 验证（每节）

1. 写 5 文件。
2. **临时**把 `exercise.cpp` 按 `example.cpp` 填好 → `cmake -S languages/cpp -B languages/cpp/build`（首次/新增目录需 re-configure，`CONFIGURE_DEPENDS` 自动）→ `cmake --build languages/cpp/build --config Release` → `ctest --test-dir languages/cpp/build -C Release -R "^<dir>$"` → **GREEN**。
   - 等价：`python -m track run --lang cpp <dir>`（它会 build + 跑该课 ctest）。注意 `track run` 跑的是 shipped exercise（RED→FAIL），所以验证 GREEN 要先用填好的 exercise。
3. 还原 `exercise.cpp` 为 RED 骨架。
4. 构建 `<dir>_example` 确认 example 编译通过。
5. 提交该课 5 文件。

> Windows 工具链：MSVC via VS2022，多配置生成器，`--config Release` 必带。见 [[cpp-toolchain-windows]]。

## 6. 站点同步（4 节全过后）

1. `site/cpp.html`：把 4 条特性的 `data-status` 由 `planned` 改 `available`（隐藏元数据；可见进度已在之前移除，无需改 totals）。
2. `python -m track site --lang cpp`：重生成 4 个详情页（stub→README 渲染）。
3. `python -m track catalog-check`：退出 0（4 条 available 匹配 lesson 目录；详情页齐全）。
4. 提交 `site/cpp.html` + `site/cpp/*.html`。

## 7. 测试策略

- 每课 `test.cpp` 是该课"掌握"的客观判据；上述"临时填 exercise→GREEN"即为作者自检。
- 现有 56 个 pytest 不受影响（课程内容是 C++，不动 Python 工具/测试）。
- 完成后 `track validate --lang cpp` 应显示这 4 课 RED（与 hello/types 一致，shipped 设计）。

## 8. 风险与取舍

- **风险：C++ 不编译/测试逻辑错。** 对策：每节强制"填 exercise→GREEN"自检 + 构建 example；这是比代码评审更强的客观门。
- **取舍：exercise shipped 为 RED。** 与既有两节一致（渐进式：学习者填 TODO 变绿）。`available` = "lesson 已建、可学"，不代表测试已过。
- **取舍：仅 4 节。** 56 节是跨多次的主体工作；本批先完成 Track 1 闭环。

## 决策记录（来自头脑风暴）

1. 首批范围：**完成 Track 1 剩余 4 节**（vs 打通主线到 OOP；vs 先做 1 节跑通）。
2. 复用既定 5 文件契约，不重新设计课程结构。
3. 目录号 03–06 沿用 roadmap 顺序；生产顺序 = 目录号。
4. 每节练习题固定（见 §3 表），决定 exercise/test 形状。
5. 验证：临时填 exercise→GREEN→还原 RED；构建 example。
