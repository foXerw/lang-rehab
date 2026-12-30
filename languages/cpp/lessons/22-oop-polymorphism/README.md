# virtual 与多态

## 学习目标
- 用 `virtual` 实现运行时多态：基类接口、派生行为。
- 理解动态分发与虚析构；会用 `override`。

## 精读

**虚函数**：基类用 `virtual` 声明的函数，通过基类引用/指针调用时，按对象的**实际类型**分发到派生版本。

```cpp
class Animal {
public:
    virtual std::string speak() const { return "..."; }
    virtual ~Animal() = default;          // 多态基类务必虚析构
};
class Dog : public Animal {
public:
    std::string speak() const override { return "Woof"; }   // override：显式标注改写
};

std::string call(const Animal& a) { return a.speak(); }
Dog d;
call(d);    // "Woof" —— 虽按 Animal& 传，却调到 Dog::speak
```

**一份接口、多种行为**：把不同派生对象放进基类指针容器，统一调用——这正是多态的价值。

**虚析构**：若要通过基类指针 `delete` 派生对象，基类析构必须是 `virtual`，否则派生部分不析构（资源泄漏/UB）。

## 常见坑
- **忘 `virtual` 无多态**：非 virtual 函数按**静态类型**调用（`Animal&` → `Animal::speak`），不"看"实际对象。
- **忘虚析构**：`delete` 基类指针时派生析构不执行 → 泄漏。多态基类必加 `virtual ~Base()`。
- **`override` 拼错不报错**：没 `override` 时，签名拼错会悄悄"新建"一个函数而非改写；加 `override` 让编译器帮你抓。

## 动手
打开 `exercise.cpp`，按 `// TODO` 让 `Dog::speak` 返回 `"Woof"`、`Cat::speak` 返回 `"Meow"`（`call` 已给，体会它通过基类引用触发派生版本），然后：

```bash
python rehab.py run --lang cpp 22-oop-polymorphism
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/classes)
- 本节引入标准：cpp98
- 上一节：继承
- 下一节：多继承与虚继承
