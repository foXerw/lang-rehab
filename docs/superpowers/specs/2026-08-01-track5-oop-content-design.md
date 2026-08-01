# Track 5「面向对象」课程内容 设计文档

- 日期：2026-08-01
- 状态：设计获批，转入实现
- 范围：C++ Track 5 的 5 节课；复用既定 5 文件契约

## 1. 五节课

| # | 目录 / id | 标准 | 前置 | 练习题 |
|---|---|---|---|---|
| 20 | `20-oop-encapsulation` / `cpp/oop/encapsulation` | cpp98 | `cpp/composite/class-basics` | `class BankAccount`：private `balance_`；`deposit(int)`、`bool withdraw(int)`（金额>余额则不改并返回 false）、`int balance() const`——维持"余额≥0"不变式 |
| 21 | `21-oop-inheritance` / `cpp/oop/inheritance` | cpp98 | `cpp/oop/encapsulation` | `class Animal`（protected `name_`、`name()`、`speak()` 返回 "..."）+ `class Dog : public Animal`（`using Animal::Animal;` 继承 ctor；`speak()` 覆盖返回 "Woof"） |
| 22 | `22-oop-polymorphism` / `cpp/oop/polymorphism` | cpp98 | `cpp/oop/inheritance` | `class Animal`（`virtual speak()`、`virtual ~Animal()`）+ `Dog`/`Cat` `override`；给定 `std::string call(const Animal&) { return a.speak(); }`；TODO 在 Dog/Cat 的 speak |
| 23 | `23-oop-multiple-inheritance` / `cpp/oop/multiple-inheritance` | cpp98 | `cpp/oop/polymorphism` | 菱形：`A{int value()const{return 42;}}`、`B: virtual public A`、`C: virtual public A`、`D: public B, public C`；`D::from_a()` 返回 `value()`（虚继承下唯一 A，无二义） |
| 24 | `24-oop-rtti` / `cpp/oop/rtti` | cpp98 | `cpp/oop/polymorphism` | `Base{virtual ~Base()}` + `Derived{int derived_value()const{return 7;}}`；`int derived_value_or_zero(const Base*)` 用 `dynamic_cast<const Derived*>` |

生产顺序 20→24（依赖链满足）。

## 2. 关键点（OOP 易踩）

- 21：`Dog` 用 `using Animal::Animal;`（cpp11 继承构造函数）让 `Dog d("Rex")` 可用；非 virtual 的 speak 是"隐藏/覆盖"但不参与多态（本节先建立，22 引入 virtual）。
- 22：基类必须有 `virtual ~Animal()`；`call(const Animal&)` 通过引用体现动态分发（派生对象传入也调到派生 speak）。
- 23：必须 `virtual public A`，否则 `D::value()` 二义；TODO 体现"虚继承下只有一个 A"。
- 24：`dynamic_cast` 要求多态基类（有 virtual）；指针失败返回 `nullptr`。

## 3. 验证（每节）

写 5 文件 → 填 exercise → 先 `cmake -S languages/cpp -B languages/cpp/build` 显式 reconfigure → `cmake --build --config Release` → `ctest -R "^<dir>$"` GREEN → 还原 RED → 重建 + 跑 example → 提交。
**重要：填好 exercise 后若 ctest 仍 FAIL，是真 bug（如断言值错），必须查、勿当 flake（Track 4 lesson 19 的 3.5→4.0 即此教训）。**

## 4. 站点同步（5 节后）

`site/cpp.html`：5 条 `data-status` planned→available。`track site` 重生成 5 个详情页。`catalog-check` 退出 0、pytest 56 全绿。提交。

## 5. 决策记录

1. 范围：Track 5 全 5 节（OOP）。
2. 各节练习题固定（见 §1）。
3. 生产方式：控制器直接生产 + 构建验证（OOP 每节仔细核对断言）。
