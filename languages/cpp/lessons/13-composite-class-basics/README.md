# class、访问控制、构造/析构

## 学习目标
- 用 `class` 把数据与操作打包，并用 `private`/`public` 控制访问（封装）。
- 理解构造函数（初始化）与析构函数（清理）的调用时机。

## 精读

**class 与访问控制**：`public` 成员是外部接口；`private` 成员是内部实现，外部不可直接访问。

```cpp
class Counter {
public:
    void increment() { ++count_; }        // 外部可调用
    int value() const { return count_; }
private:
    int count_;                           // 外部不可访问
};
```

**构造函数**：对象创建时调用，用来初始化成员。优先用**成员初始化列表**。

```cpp
Counter() : count_(0) {}
```

**析构函数**：对象销毁时（离开作用域 / `delete`）调用，用来释放资源——这是 RAII 的基础。

**const 成员函数**：`int value() const` 承诺不修改对象，可被 `const` 对象调用。

## 常见坑
- **成员未初始化**：局部 class 对象的成员默认未初始化——务必在构造函数（初始化列表）里给值。
- **struct vs class 的默认访问**：struct 默认 public、class 默认 private；混用时易踩。需要封装用 class。
- **忘记 const**：不改对象的成员函数应标 `const`，否则 `const` 对象无法调用它（后续 OOP track 详谈 const 正确性）。

## 动手
打开 `exercise.cpp`，按 `// TODO` 补完 `increment`（自增）和 `value`（返回值），然后：

```bash
python rehab.py run --lang cpp 13-composite-class-basics
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/classes)
- 本节引入标准：cpp98
- 上一节：struct 与聚合
- 下一节：enum / enum class
