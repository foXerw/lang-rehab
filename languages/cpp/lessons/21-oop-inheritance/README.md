# 继承

## 学习目标
- 用 `class Dog : public Animal` 表达 **IS-A** 关系，复用基类接口与实现。
- 理解 `protected`、构造链、派生类对基类方法的覆盖。

## 精读

**派生类**继承基类的成员（数据与方法），可新增或覆盖。

```cpp
class Animal {
public:
    explicit Animal(std::string name) : name_(name) {}
    std::string name() const { return name_; }
    std::string speak() const { return "..."; }
protected:
    std::string name_;            // protected：派生类可访问，外部不行
};

class Dog : public Animal {       // Dog 是一种 Animal
public:
    explicit Dog(std::string name) : Animal(name) {}   // 构造基类部分
    std::string speak() const { return "Woof"; }       // 覆盖基类 speak
};
```

**构造链**：构造派生类时先构造基类部分（`Animal(name)`），再构造派生部分；析构顺序相反。

**访问控制**：`public` 继承 → 基类的 public 在派生类仍 public；`protected` 成员对派生类可见、对外部不可见。

## 常见坑
- **非 virtual 的"覆盖"不参与多态**：本节 `Dog::speak` 隐藏了基类版本，但通过 `Animal&` 调用 `speak()` 仍走基类——要动态分发需 `virtual`（下一节）。
- **构造忘记初始化基类**：派生类 ctor 应用初始化列表调基类 ctor，否则基类部分默认构造（可能没有默认 ctor 而报错）。
- **protected 滥用**：暴露太多 protected 会削弱封装；优先用基类的 public/protected 方法访问，而非直接碰数据。

## 动手
打开 `exercise.cpp`，按 `// TODO` 让 `Dog::speak()` 返回 `"Woof"`，然后：

```bash
python rehab.py run --lang cpp 21-oop-inheritance
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/classes)
- 本节引入标准：cpp98
- 上一节：封装与不变式
- 下一节：virtual 与多态
