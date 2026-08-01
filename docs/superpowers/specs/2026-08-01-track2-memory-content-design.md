# Track 2「指针/引用/内存」课程内容 设计文档

- 日期：2026-08-01
- 状态：已通过头脑风暴（设计表获批），转入实现
- 范围：C++ Track 2 的 5 节课；复用既定 5 文件契约（见 Track 1）

---

## 1. 定位

Track 1（基础）已齐。本批做 Track 2（指针/引用/内存，5 节），沿用既定 5 文件契约与生产循环（写 5 文件 → 填 exercise 跑 ctest GREEN → 还原 RED → 构建 example → 提交）。批次末把这 5 条特性在 `site/cpp.html` 标 `available` + `track site` 重生成详情页 + `catalog-check`。

## 2. 五节课

| # | 目录 / id | 标准 | 前置 | 教什么 | 练习题 | 常见坑 |
|---|---|---|---|---|---|---|
| 07 | `07-memory-pointers` / `cpp/memory/pointers` | cpp98 | `cpp/basics/scope-lifetime` | 取址 `&`、解引用 `*`、`nullptr`、指针遍历数组、指针算术 | `int value_at(const int* p)`；`int sum_array(const int* a, int n)` | 未初始化指针、空指针解引用、越界 |
| 08 | `08-memory-references` / `cpp/memory/references` | cpp98 | `cpp/memory/pointers` | lvalue 引用即别名、必须初始化、引用 vs 指针、const 引用 | `void increment(int&)`；`int& larger(int& a, int& b)` | 必须初始化、不能重绑定、返回局部引用悬空 |
| 09 | `09-memory-const` / `cpp/memory/const` | cpp11 | `cpp/memory/references` | `const` 变量、`const T*` vs `T* const`、`constexpr`、const 正确性 | `constexpr int square(int)`；`long sum_range(const int* first, const int* last)` | `const T*` vs `T* const` 混淆、constexpr 限制、const 传播 |
| 10 | `10-memory-new-delete` / `cpp/memory/new-delete` | cpp98 | `cpp/memory/pointers` | `new`/`delete`、`new[]`/`delete[]`、堆 vs 栈、泄漏、智能指针引子 | `int* make_int(int v)`；`int* make_array(int n, int init)` | 忘 `delete` 泄漏、`new[]` 配 `delete` 是 UB、优先智能指针 |
| 11 | `11-memory-string-view` / `cpp/memory/string-view` | cpp17 | `cpp/memory/references` | `std::string` 基础、`std::string_view`(cpp17) 非拥有只读 | `int count_char(std::string_view s, char c)` | `string_view` 指向临时量悬空、隐式转换 |

生产顺序 07→11（每节前置届时都已存在）。

## 3. 每节代码（执行源头）

### 07 pointers
- meta: id `cpp/memory/pointers`, track `memory`, order 7, prereq `["cpp/basics/scope-lifetime"]`, cpp98.
- exercise(RED): `int value_at(const int* p){return 0;}` / `int sum_array(const int* a, int n){return 0;}`.
- test: `value_at(&x)` 解引用；`sum_array(a,5)==15`, `sum_array(a,0)==0`.
- example: `value_at`=`*p`；`sum_array` 用 `a[i]` 累加；main 演示取址/解引用/`*p=99` 写/`nullptr`/数组.

### 08 references
- meta: id `cpp/memory/references`, order 8, prereq `["cpp/memory/pointers"]`, cpp98.
- exercise(RED): `void increment(int&){}` / `int& larger(int& a,int& b){return a;}`.
- test: `increment(v)` v5→6；`larger(a,b)=100` 后 b==100、a 不变.
- example: `increment`=`++x`；`larger`=`return a>=b?a:b;`；main 演示引用修改 + `larger(a,b)=100`.

### 09 const
- meta: id `cpp/memory/const`, order 9, prereq `["cpp/memory/references"]`, cpp11.
- exercise(RED): `constexpr int square(int){return 0;}` / `long sum_range(const int* first,const int* last){return 0;}`.
- test: `constexpr int t=square(5); t==25`, `square(-3)==9`；`sum_range(a,a+3)==60`, `sum_range(a,a)==0`.
- example: `square`=`x*x`（单 return，cpp11 constexpr 合法）；`sum_range` 用 `const int* p` 遍历；main 演示 constexpr 编译期 + const 变量.

### 10 new-delete
- meta: id `cpp/memory/new-delete`, order 10, prereq `["cpp/memory/pointers"]`, cpp98.
- exercise(RED): `int* make_int(int){return nullptr;}` / `int* make_array(int n,int init){return nullptr;}`.
- test: `make_int(42)` 非空且 `*p==42` 后 `delete p`；`make_array(3,7)` 三元素都 7 后 `delete[] a`.
- example: `make_int`=`new int(v)`；`make_array`=`new int[n]` 填充；main 演示 `delete` 与 `delete[]`，注释提智能指针引子.

### 11 string-view
- meta: id `cpp/memory/string-view`, order 11, prereq `["cpp/memory/references"]`, cpp17.
- exercise(RED): `int count_char(std::string_view s,char c){return 0;}`（含 `#include <string_view>`）.
- test: `count_char("banana",'a')==3`、`("hello",'l')==2`、`("cpp",'z')==0`、`std::string s="abracadabra"; count_char(s,'a')==5`（含 `#include <string>`）.
- example: `count_char` range-for 计数；main 演示 `string_view sv = name`（非拥有视图）.

## 4. 验证（每节）

写 5 文件 → 临时填 exercise → `cmake -S languages/cpp -B languages/cpp/build && cmake --build languages/cpp/build --config Release` → `ctest --test-dir languages/cpp/build -C Release -R "^<dir>$"` GREEN → 还原 exercise RED → 重建（RED 编译）→ 跑 `<dir>_example`。提交。

## 5. 站点同步（5 节后）

`site/cpp.html`：5 条 `data-status` planned→available。`python -m track site --lang cpp` 重生成 5 个详情页。`catalog-check` 退出 0、pytest 56 全绿。提交。

## 6. 决策记录

1. 范围：Track 2 全 5 节。
2. pointers 前置取 `cpp/basics/scope-lifetime`（生命周期→内存 的概念桥梁）。
3. 每节练习题固定（见 §2/§3）。
4. 生产方式：因 provider 限流，由控制器（主会话）直接生产 + 构建验证（ctest GREEN 是客观门）。
