# C++ 复健路线图

11 条 track / 58 节，按依赖渐进。每节标注 `introduced`（哪个标准引入）。打勾者为已落地。

## Track 1 · 基础 (6)
- [x] `cpp/basics/hello` — Hello, World 与 main `[cpp98]`
- [x] `cpp/basics/types` — 基本类型与 auto `[cpp11]`  ← 前置 hello
- [ ] `cpp/basics/control-flow` — 控制流 if/for/while/range-for `[cpp11]` ← 前置 types
- [ ] `cpp/basics/functions` — 函数、参数传递、默认参数 `[cpp98]` ← 前置 control-flow
- [ ] `cpp/basics/scope-lifetime` — 作用域与生命周期 `[cpp98]` ← 前置 functions
- [ ] `cpp/basics/arith-operators` — 运算符与表达式 `[cpp98]` ← 前置 types

## Track 2 · 指针/引用/内存 (5) ← 前置 basics
- [ ] `cpp/memory/pointers` — 指针与数组 `[cpp98]`
- [ ] `cpp/memory/references` — 引用 (lvalue ref) `[cpp98]` ← 前置 pointers
- [ ] `cpp/memory/const` — const 与 constexpr `[cpp11]` ← 前置 references
- [ ] `cpp/memory/new-delete` — 动态内存 new/delete `[cpp98]` ← 前置 pointers
- [ ] `cpp/memory/string-view` — string 与 string_view `[cpp17]` ← 前置 references

## Track 3 · 复合类型 (4) ← 前置 memory/references
- [ ] `cpp/composite/struct` — struct 与聚合 `[cpp98]`
- [ ] `cpp/composite/class-basics` — class、访问控制、构造/析构 `[cpp98]` ← 前置 struct
- [ ] `cpp/composite/enum` — enum / enum class `[cpp11]` ← 前置 basics
- [ ] `cpp/composite/structured-bindings` — 结构化绑定 `[cpp17]` ← 前置 struct

## Track 4 · 函数进阶 (4) ← 前置 functions
- [ ] `cpp/funcs/overloading` — 重载与 name lookup `[cpp98]`
- [ ] `cpp/funcs/function-pointers` — 函数指针与 std::function `[cpp98]` ← 前置 overloading
- [ ] `cpp/funcs/lambda` — lambda 表达式 `[cpp11]` ← 前置 function-pointers
- [ ] `cpp/funcs/generic-lambda` — 泛型 lambda `[cpp14]` ← 前置 lambda

## Track 5 · 面向对象 (5) ← 前置 class-basics
- [ ] `cpp/oop/encapsulation` — 封装与不变式 `[cpp98]`
- [ ] `cpp/oop/inheritance` — 继承 `[cpp98]` ← 前置 encapsulation
- [ ] `cpp/oop/polymorphism` — virtual 与多态 `[cpp98]` ← 前置 inheritance
- [ ] `cpp/oop/multiple-inheritance` — 多继承与虚继承 `[cpp98]` ← 前置 polymorphism
- [ ] `cpp/oop/rtti` — RTTI: dynamic_cast / typeid `[cpp98]` ← 前置 polymorphism

## Track 6 · 资源与移动语义 (6) ← 前置 polymorphism/references
- [ ] `cpp/resource/raii` — RAII `[cpp98]`
- [ ] `cpp/resource/move` — 右值引用与移动语义 `[cpp11]` ← 前置 references
- [ ] `cpp/resource/perfect-forwarding` — 完美转发 std::forward `[cpp11]` ← 前置 move
- [ ] `cpp/resource/smart-pointers` — unique_ptr / shared_ptr / weak_ptr `[cpp11]` ← 前置 raii
- [ ] `cpp/resource/exceptions` — 异常与异常安全等级 `[cpp98]` ← 前置 raii
- [ ] `cpp/resource/rule-of-5` — 三/五/零法则 `[cpp11]` ← 前置 move

## Track 7 · 模板 (6) ← 前置 functions
- [ ] `cpp/templates/function-templates` — 函数模板 `[cpp98]`
- [ ] `cpp/templates/class-templates` — 类模板 `[cpp98]` ← 前置 function-templates
- [ ] `cpp/templates/specialization` — 特化与偏特化 `[cpp98]` ← 前置 class-templates
- [ ] `cpp/templates/variadic` — 可变参数模板 `[cpp11]` ← 前置 class-templates
- [ ] `cpp/templates/ctad` — 类模板参数推导 CTAD `[cpp17]` ← 前置 class-templates
- [ ] `cpp/templates/concepts` — concepts 与约束 `[cpp20]` ← 前置 variadic

## Track 8 · 标准库 (6) ← 前置 basics
- [ ] `cpp/stdlib/containers` — 容器总览 (vector/map/unordered_map) `[cpp98]`
- [ ] `cpp/stdlib/iterators` — 迭代器 `[cpp98]` ← 前置 containers
- [ ] `cpp/stdlib/algorithms` — `<algorithm>` `[cpp98]` ← 前置 iterators
- [ ] `cpp/stdlib/ranges` — ranges `[cpp20]` ← 前置 algorithms
- [ ] `cpp/stdlib/optional-variant` — optional/variant/any/tuple `[cpp17]` ← 前置 class-basics
- [ ] `cpp/stdlib/string-regex` — string 与正则 `[cpp11]` ← 前置 string-view

## Track 9 · 并发 (5) ← 前置 smart-pointers/functions
- [ ] `cpp/concurrency/thread` — thread 基础 `[cpp11]`
- [ ] `cpp/concurrency/mutex` — mutex / lock_guard / lock `[cpp11]` ← 前置 thread
- [ ] `cpp/concurrency/async-future` — async / future / promise `[cpp11]` ← 前置 thread
- [ ] `cpp/concurrency/atomics` — 原子操作与内存序 `[cpp11]` ← 前置 thread
- [ ] `cpp/concurrency/coroutines` — 协程 coroutines `[cpp20]` ← 前置 async-future

## Track 10 · 现代 C++ 精选 (5) ← 前置 concepts/ranges
- [ ] `cpp/modern/constexpr` — constexpr/consteval/constinit `[cpp14/20]` ← 前置 const
- [ ] `cpp/modern/spaceship` — 三路比较 `<=>` `[cpp20]` ← 前置 basics
- [ ] `cpp/modern/modules` — modules `[cpp20]` ← 前置 basics
- [ ] `cpp/modern/rewrite` — 用 concept/ranges/模块综合重写一例 `[cpp20]` ← 前置 modules
- [ ] `cpp/modern/cpp23` — C++23 亮点 (expected/print/deducing this) `[cpp23]` ← 前置 modules

## Track 11 · 进阶与工程 (6) ← 前置 templates
- [ ] `cpp/advanced/type-deduction` — 类型推导深度 (decltype) `[cpp11]`
- [ ] `cpp/advanced/sfinae` — SFINAE 与 if constexpr `[cpp17]` ← 前置 type-deduction
- [ ] `cpp/advanced/type-traits` — type traits `[cpp11]` ← 前置 sfinae
- [ ] `cpp/advanced/ub` — 未定义行为 (UB) 与常见坑 `[cpp98]`
- [ ] `cpp/advanced/toolchain` — 工具链: CMake/clang-tidy/sanitizers/gdb `[n/a]`
- [ ] `cpp/advanced/compilation-model` — 编译模型 / ODR / 头文件 `[cpp98]`

> 完成情况随课程落地由工具的 `progress.md` 反映；本表是内容规划骨架。
