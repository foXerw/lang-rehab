# Track 1「基础」课程内容 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement task-by-task. Steps use checkbox (`- [ ]`) syntax.

**Goal:** 生产 Track 1 剩余 4 节课（control-flow / functions / scope-lifetime / arith-operators），各 5 文件、构建+测试验证、exercise 以 RED 交付；更新站点。

**Architecture:** 复用既定 5 文件契约（见 hello/types）。CMake `GLOB lessons/* + CONFIGURE_DEPENDS` 自动发现新目录，无需改 CMakeLists。每节：写 5 文件 → 临时填 exercise 跑测试 GREEN → 还原 RED → 构建 example → 提交。4 节后：`site/cpp.html` 4 条 `available` + `track site` 重生成 + `catalog-check`。

**Tech Stack:** C++20（MSVC via VS2022，多配置生成器，必带 `--config Release`）；doctest 单头。

## Global Constraints

- **5 文件契约**：每节 `meta.toml`/`README.md`/`example.cpp`/`exercise.cpp`/`test.cpp`，结构与 hello/types 一致。
- `test.cpp` 固定：`#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN` + `#include "doctest.h"` + `#include "exercise.cpp"` + `TEST_CASE`/`CHECK`。
- `exercise.cpp` shipped 为 **RED**（TODO + 占位返回）；`example.cpp` 是完整参考（含 `main`）。
- 目录名仅 `[0-9A-Za-z-]`（作 ctest `-R` 模式 `^<dir>$`）；`id` 全局唯一稳定。
- `meta.toml` 的 id/track/order/prerequisites/introduced 必须与 `docs/roadmap.md` 一致。
- **Windows 工具链**：MSVC；构建命令必带 `--config Release`。配置/构建/测试命令见每任务。
- 运行：CLI `python -m track ...`；pytest `python -m pytest`。每任务末尾单独提交。
- 不改 `CMakeLists.txt`、不改 Python 工具/测试。

## 构建命令（所有 lesson 任务通用）

```bash
cd languages/cpp
cmake -S . -B build                       # re-configure（CONFIGURE_DEPENDS 拾取新目录）
cmake --build build --config Release      # 构建所有 _test 与 _example
ctest --test-dir build -C Release -R "^<dir>$" --output-on-failure   # 跑某课测试
```

---

## Task 1: `03-basics-control-flow`

**Files:**
- Create: `languages/cpp/lessons/03-basics-control-flow/{meta.toml,README.md,example.cpp,exercise.cpp,test.cpp}`

- [ ] **Step 1: 写 5 文件**

`meta.toml`:
```toml
id = "cpp/basics/control-flow"
title = "控制流 if/for/while/range-for"
track = "basics"
order = 3
prerequisites = ["cpp/basics/types"]
introduced = "cpp11"
tags = ["if", "for", "while", "switch", "range-for"]
objective = "用分支与循环表达程序逻辑，避开悬空 else、漏 break 等坑。"
```

`exercise.cpp`（RED 骨架）:
```cpp
// 动手练习：补完下面两个函数，让 test.cpp 的断言通过。不要改签名。
#include <string>

// 返回 "positive" / "negative" / "zero"。
std::string sign_label(int n) {
    // TODO: 用 if/else 判断 n 的正负
    return "";  // 占位
}

// 返回 1+2+...+n；n<=0 时返回 0。
int sum_to(int n) {
    // TODO: 用循环累加
    return 0;  // 占位
}
```

`test.cpp`:
```cpp
#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("sign_label classifies sign") {
    CHECK(sign_label(5) == "positive");
    CHECK(sign_label(-3) == "negative");
    CHECK(sign_label(0) == "zero");
}

TEST_CASE("sum_to accumulates with a loop") {
    CHECK(sum_to(5) == 15);
    CHECK(sum_to(1) == 1);
    CHECK(sum_to(0) == 0);
    CHECK(sum_to(-2) == 0);
}
```

`example.cpp`（参考答案 + main 演示）:
```cpp
// 完整可运行示例：照着读。
#include <iostream>
#include <string>
#include <vector>

std::string sign_label(int n) {
    if (n > 0) return "positive";
    else if (n < 0) return "negative";
    else return "zero";
}

int sum_to(int n) {
    int s = 0;
    for (int i = 1; i <= n; ++i) s += i;
    return s;
}

int main() {
    std::cout << sign_label(7) << "\n"
              << sign_label(-2) << "\n"
              << sign_label(0) << "\n";
    std::cout << "sum_to(5) = " << sum_to(5) << "\n";

    // switch：注意每个 case 末尾的 break
    int code = 2;
    switch (code) {
        case 1: std::cout << "one\n"; break;
        case 2: std::cout << "two\n"; break;
        default: std::cout << "other\n"; break;
    }

    // range-for (C++11)：遍历容器，用 const auto& 避免拷贝
    for (const auto& x : std::vector<int>{1, 2, 3}) {
        std::cout << x << " ";
    }
    std::cout << "\n";
    return 0;
}
```

`README.md`（四段，风格同 hello）：
- **学习目标**：会用 if/else、switch、for/while、range-for；懂 break/continue 与 `?:`。
- **精读**：分支（if/else、switch 与 break）、循环（for/while/do-while）、range-for 配 `const auto&`、`?:` 三元；含可运行片段。
- **常见坑**：悬空 else（else 绑最近未配对的 if，加花括号）、switch 漏 break 导致贯穿、range-for 按值拷贝（用 `const auto&`）。
- **动手**：补 `exercise.cpp` 两个函数，`track run --lang cpp 03-basics-control-flow` 变绿即掌握。

- [ ] **Step 2: 临时填 exercise 验证 GREEN**

把 `exercise.cpp` 的两个 TODO 按-example 实现（`sign_label` 用 if/else；`sum_to` 用 for 累加），然后：
```bash
cd languages/cpp
cmake -S . -B build && cmake --build build --config Release
ctest --test-dir build -C Release -R "^03-basics-control-flow$" --output-on-failure
```
Expected: 2 test cases PASS。

- [ ] **Step 3: 还原 exercise 为 RED 骨架 + 构建 example**

把 `exercise.cpp` 改回 Step 1 的占位版本（`return ""` / `return 0`）。重新构建确认 RED 版仍编译、example 编译：
```bash
cmake --build build --config Release
./build/Release/03-basics-control-flow_example.exe   # 跑通 example（Windows .exe）
```
（shipped 状态下 ctest 跑该课会是 FAIL=RED，符合设计。）

- [ ] **Step 4: 提交**
```bash
git add languages/cpp/lessons/03-basics-control-flow/
git commit -m "feat(cpp): lesson 03 control-flow (red)"
```

---

## Task 2: `04-basics-functions`

**Files:** `languages/cpp/lessons/04-basics-functions/{meta.toml,README.md,example.cpp,exercise.cpp,test.cpp}`

- [ ] **Step 1: 写 5 文件**

`meta.toml`:
```toml
id = "cpp/basics/functions"
title = "函数、参数传递、默认参数"
track = "basics"
order = 4
prerequisites = ["cpp/basics/control-flow"]
introduced = "cpp98"
tags = ["function", "reference", "default-argument", "overload"]
objective = "定义函数，区分值传递与引用传递，会用默认实参与重载。"
```

`exercise.cpp`（RED）:
```cpp
// 动手练习：补完函数，让 test.cpp 通过。不要改签名（含默认参数）。
#include <string>

int add(int a, int b) {
    // TODO: 返回 a + b
    return 0;
}

// 引用参数：把 x 改成原来的 3 倍。
void triple(int& x) {
    // TODO
}

// 默认参数在声明处给出（这里即定义处）。
std::string greet(const std::string& name, const std::string& greeting = "Hello") {
    // TODO: 返回 "<greeting>, <name>"
    return "";
}
```

`test.cpp`:
```cpp
#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("add returns the sum") {
    CHECK(add(2, 3) == 5);
    CHECK(add(-1, 1) == 0);
}

TEST_CASE("triple mutates through a reference") {
    int v = 4;
    triple(v);
    CHECK(v == 12);
}

TEST_CASE("greet uses default and override") {
    CHECK(greet("Ada") == "Hello, Ada");
    CHECK(greet("Ada", "Hi") == "Hi, Ada");
}
```

`example.cpp`:
```cpp
// 完整可运行示例：照着读。
#include <iostream>
#include <string>

int add(int a, int b) { return a + b; }

void triple(int& x) { x *= 3; }  // 引用：直接修改调用方的变量

std::string greet(const std::string& name, const std::string& greeting = "Hello") {
    return greeting + ", " + name;
}

// 重载：同名函数，参数不同。
void show(int x) { std::cout << "int: " << x << "\n"; }
void show(const std::string& s) { std::cout << "str: " << s << "\n"; }

int main() {
    std::cout << add(2, 3) << "\n";

    int v = 7;
    triple(v);  // 按引用传入，v 被修改
    std::cout << "v = " << v << "\n";

    std::cout << greet("Ada") << "\n";          // 用默认 greeting
    std::cout << greet("Ada", "Hi") << "\n";    // 覆盖默认

    show(42);
    show("hi");
    return 0;
}
```

`README.md`：学习目标（定义/声明、值 vs 引用、默认实参、重载）/ 精读（值传递不改原对象、引用传递、默认参数在声明处、重载解析）/ 常见坑（按值传递不修改原对象、临时量不能绑非 const 引用、默认参数只在声明处写一次、重载二义性）/ 动手（`track run --lang cpp 04-basics-functions`）。

- [ ] **Step 2: 填 exercise 验证 GREEN**

按 example 实现 exercise 三函数，构建 + `ctest -R "^04-basics-functions$"` → PASS。
- [ ] **Step 3: 还原 RED + 构建 example**

exercise 改回占位；`cmake --build`；跑 `04-basics-functions_example`。
- [ ] **Step 4: 提交** `feat(cpp): lesson 04 functions (red)`

---

## Task 3: `05-basics-scope-lifetime`

**Files:** `languages/cpp/lessons/05-basics-scope-lifetime/{meta.toml,README.md,example.cpp,exercise.cpp,test.cpp}`

- [ ] **Step 1: 写 5 文件**

`meta.toml`:
```toml
id = "cpp/basics/scope-lifetime"
title = "作用域与生命周期"
track = "basics"
order = 5
prerequisites = ["cpp/basics/functions"]
introduced = "cpp98"
tags = ["scope", "lifetime", "static", "raii"]
objective = "理解块作用域、static 局部与对象生命周期，为 RAII 打基础。"
```

`exercise.cpp`（RED）:
```cpp
// 动手练习：补完函数，让 test.cpp 通过。不要改签名。

// 用 static 局部计数器：每次调用返回递增 id（第一次返回 1，之后 2, 3, ...）。
int next_id() {
    // TODO
    return 0;
}
```

`test.cpp`:
```cpp
#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("next_id returns increasing ids via a static local") {
    CHECK(next_id() == 1);
    CHECK(next_id() == 2);
    CHECK(next_id() == 3);
}
```

`example.cpp`:
```cpp
// 完整可运行示例：照着读。
#include <iostream>

int next_id() {
    static int counter = 0;   // static 局部：只初始化一次，跨调用保持
    return ++counter;
}

int main() {
    std::cout << next_id() << " " << next_id() << " " << next_id() << "\n";  // 1 2 3

    // 块作用域：x 只在内层花括号里可见、存活
    {
        int x = 10;
        std::cout << "inner x = " << x << "\n";
    }
    // 此处 x 已不存在——名字只在自己的作用域内可见

    return 0;
}
```

`README.md`：学习目标（块作用域、名字隐藏、static 局部、生命周期、RAII 引子）/ 精读（作用域=可见性、生命周期=存活期、static 局部初始化一次、构造/析构时机、为何 RAII 可行）/ 常见坑（返回局部变量的引用/指针→悬空引用、static 的初始化时机、内层名字隐藏外层）/ 动手（`track run --lang cpp 05-basics-scope-lifetime`）。

- [ ] **Step 2: 填 exercise 验证 GREEN** —— `static int counter=0; return ++counter;`，`ctest -R "^05-basics-scope-lifetime$"` → PASS。
- [ ] **Step 3: 还原 RED + 构建 example** —— exercise 改回 `return 0`；构建；跑 example。
- [ ] **Step 4: 提交** `feat(cpp): lesson 05 scope-lifetime (red)`

---

## Task 4: `06-basics-arith-operators`

**Files:** `languages/cpp/lessons/06-basics-arith-operators/{meta.toml,README.md,example.cpp,exercise.cpp,test.cpp}`

- [ ] **Step 1: 写 5 文件**

`meta.toml`:
```toml
id = "cpp/basics/arith-operators"
title = "运算符与表达式"
track = "basics"
order = 6
prerequisites = ["cpp/basics/types"]
introduced = "cpp98"
tags = ["operators", "precedence", "arithmetic", "ub"]
objective = "掌握算术/关系/逻辑/位运算符与优先级，避开整数除法与溢出坑。"
```

`exercise.cpp`（RED）:
```cpp
// 动手练习：补完函数，让 test.cpp 通过。不要改签名。

// 用 % 判断偶数。
bool is_even(int n) {
    // TODO
    return false;
}

// 把 x 限制在 [lo, hi] 区间内。
int clamp(int x, int lo, int hi) {
    // TODO
    return x;
}
```

`test.cpp`:
```cpp
#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("is_even uses modulo") {
    CHECK(is_even(4));
    CHECK(!is_even(7));
    CHECK(is_even(0));
}

TEST_CASE("clamps into range") {
    CHECK(clamp(5, 0, 10) == 5);
    CHECK(clamp(-1, 0, 10) == 0);
    CHECK(clamp(99, 0, 10) == 10);
}
```

`example.cpp`:
```cpp
// 完整可运行示例：照着读。
#include <iostream>

bool is_even(int n) { return n % 2 == 0; }

int clamp(int x, int lo, int hi) {
    if (x < lo) return lo;
    if (x > hi) return hi;
    return x;
}

int main() {
    std::cout << std::boolalpha;
    std::cout << "is_even(4)=" << is_even(4) << "\n";

    // 整数除法截断
    std::cout << "7/2=" << (7 / 2) << "\n";        // 3，不是 3.5
    std::cout << "7%2=" << (7 % 2) << "\n";        // 1

    // 前置 vs 后置 ++
    int i = 1;
    std::cout << (++i) << "\n";   // 2（前置：先自增再取值）
    std::cout << (i++) << "\n";   // 2（后置：先取值再自增）

    std::cout << "clamp(-1,0,10)=" << clamp(-1, 0, 10) << "\n";
    return 0;
}
```

`README.md`：学习目标（算术/关系/逻辑/位运算符、复合赋值、`++i`/`i++`、优先级）/ 精读（算术与 `%`、关系逻辑、位运算、前置/后置自增、优先级表要点）/ 常见坑（整数除法截断、有符号溢出是 UB、`a & b == c` 因 `==` 优先级更高而错、`i++` vs `++i`）/ 动手（`track run --lang cpp 06-basics-arith-operators`）。

- [ ] **Step 2: 填 exercise 验证 GREEN** —— `is_even` 用 `%2==0`；`clamp` 用两个 if；`ctest -R "^06-basics-arith-operators$"` → PASS。
- [ ] **Step 3: 还原 RED + 构建 example**
- [ ] **Step 4: 提交** `feat(cpp): lesson 06 arith-operators (red)`

---

## Task 5: 站点同步（4 节 available + 重生成详情页）

**Files:**
- Modify: `site/cpp.html`（4 条 `data-status` planned→available）
- Regenerate: `site/cpp/03-basics-control-flow.html` 等 4 个（由 `track site`）

- [ ] **Step 1: 改 `site/cpp.html` 的 4 条 `data-status`**

把这 4 条特性的 status span（`<li data-feature="...">` 上的 `data-status`）由 `planned` 改为 `available`：
`cpp/basics/control-flow`、`cpp/basics/functions`、`cpp/basics/scope-lifetime`、`cpp/basics/arith-operators`。仅改这 4 个 `data-status` 值，其余不动。

- [ ] **Step 2: 重生成详情页**
```bash
python -m track site --lang cpp
```
Expected：这 4 个 `site/cpp/<slug>.html` 由 stub 变成 README 渲染内容（含学习目标/精读等）。

- [ ] **Step 3: 校验闭环**
```bash
python -m track catalog-check --lang cpp   # 退出 0：4 条 available 匹配 lesson 目录；详情页齐全
python -m pytest -q                         # 56 全绿（不受影响，确认无回归）
```
Expected：catalog-check `✓ 目录页与课程一致` exit 0；pytest 全绿。

- [ ] **Step 4: 提交**
```bash
git add site/cpp.html site/cpp/
git commit -m "feat(site): mark Track 1 basics available; regenerate 4 detail pages"
```

---

## Self-Review（写完后已自查）

- **Spec 覆盖**：§3 四节课 → Task 1–4；§5 验证 → 每任务 Step 2/3；§6 站点 → Task 5；§4 契约 → Global Constraints + 每文件。无遗漏。
- **占位符**：每节 meta/test/exercise/example 均为完整可编译 C++；README 给出四段要点（实现者填散文，非 TBD）。
- **一致性**：id/track/order/prerequisites/introduced 与 roadmap 一致；exercise 签名与 test 断言、example 实现三者对齐；目录号 03–06 单调。
- **可验证**：每节"填 exercise→GREEN→还原 RED"是客观门；Task 5 catalog-check 是站点闭环门。
