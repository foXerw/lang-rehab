# RTTI: dynamic_cast / typeid

## 学习目标
- 用 `dynamic_cast` 做**安全的向下转型**（运行时检查类型）。
- 认识 RTTI（运行时类型信息）与 `typeid`。

## 精读

**dynamic_cast**：把基类指针/引用转成派生类型，运行时检查对象**实际**是否为该派生类型。

```cpp
class Base { public: virtual ~Base() = default; };
class Derived : public Base { public: int derived_value() const { return 7; } };

const Derived* d = dynamic_cast<const Derived*>(base_ptr);
// base_ptr 实际指向 Derived → d 非空；否则 → d == nullptr（指针转型失败返回空）
if (d) d->derived_value();
```

指针转型失败返回 `nullptr`；**引用**转型失败抛 `std::bad_cast`（引用不能为空）。

**typeid**：`typeid(obj).name()` 给出类型名（名字编译器相关）；可比较 `typeid(a) == typeid(b)`。

## 常见坑
- **基类必须多态**：`dynamic_cast` 要求基类至少有一个 `virtual` 函数（这里是虚析构），否则编译错误。
- **引用转型抛异常**：`dynamic_cast<Derived&>` 失败抛 `std::bad_cast`，与指针不同。
- **滥用 RTTI 多半是设计问题**：频繁 `dynamic_cast` 往往说明该用虚函数（多态）而非"查类型再分支"。

## 动手
打开 `exercise.cpp`，按 `// TODO` 用 `dynamic_cast` 补完 `derived_value_or_zero`，然后：

```bash
python rehab.py run --lang cpp 24-oop-rtti
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/classes)
- 本节引入标准：cpp98
- 上一节：多继承与虚继承
