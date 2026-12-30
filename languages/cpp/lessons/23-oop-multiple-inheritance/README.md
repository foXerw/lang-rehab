# 多继承与虚继承

## 学习目标
- 理解多继承（一个类继承多个基类）与菱形结构。
- 用**虚继承**（`virtual public`）合并共享基类，消除二义。

## 精读

**菱形结构**：`D` 同时继承 `B` 和 `C`，而 `B`、`C` 又都继承 `A`。若普通继承，`D` 里会有**两个** `A` 子对象——访问 `A` 的成员就二义了。

```cpp
class A { public: int value() const { return 42; } };
class B : virtual public A {};     // 虚继承：承诺与别人共享同一个 A
class C : virtual public A {};
class D : public B, public C {};   // 菱形；因 B、C 虚继承 A，D 里只有一个 A

D d;
d.value();    // 42（无二义——只有一个 A）
```

**虚继承**：`B` 和 `C` 都 `virtual public A` 时，最派生类（`D`）只创建**一个** `A` 子对象，`B` 和 `C` 共享它。

## 常见坑
- **菱形二义**：不用虚继承时 `d.value()` 编译器不知走 B 的 A 还是 C 的 A → 二义错误。
- **虚继承的开销与复杂**：虚基有额外间接，构造也由最派生类负责——能用组合（has-a）解决就别上多继承。
- **优先组合**：现代 C++ 倾向"组合优于继承"，多继承（尤其带菱形）尽量少用。

## 动手
打开 `exercise.cpp`，按 `// TODO` 让 `D::from_a()` 返回 `value()`（体会虚继承下无二义），然后：

```bash
python rehab.py run --lang cpp 23-oop-multiple-inheritance
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/classes)
- 本节引入标准：cpp98
- 上一节：virtual 与多态
- 下一节：RTTI: dynamic_cast / typeid
