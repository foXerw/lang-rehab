# 类模板

## 学习目标
- 用 `template <typename T> class C` 把类的"元素类型"参数化。
- 理解实例化 `C<int>`、类模板的成员函数。

## 精读

**类模板**：把类型作参数，生成一族类。

```cpp
template <typename T>
class Box {
public:
    explicit Box(T v) : value_(v) {}
    T get() const { return value_; }
private:
    T value_;
};

Box<int> bi(42);            // 实例化 Box<int>
Box<std::string> bs("hi");  // 实例化 Box<std::string>
bi.get();                   // 42
```

不同 `T` 生成不同的类（`Box<int>` 与 `Box<std::string>` 是两个类型）。

**成员函数**：类模板的成员函数本身也是模板；定义在类内（本课）或在类外加 `template <typename T> T Box<T>::get() const {...}`。

## 常见坑
- **使用时必须指定 `T`**（除非用 CTAD，C++17）：`Box b(42)` 在 C++17 前报错（要 `Box<int>`）。
- **类外定义成员函数**：须带 `template <typename T>` 与 `Box<T>::` 前缀，容易写漏。
- **依赖类型要 `typename`**：在模板内引用依赖 `T` 的嵌套类型时，需 `typename T::iterator`（编译器不知它是不是类型）。

## 动手
打开 `exercise.cpp`，按 `// TODO` 让 `get()` 返回存储的值，然后：

```bash
python rehab.py run --lang cpp 32-templates-class-templates
```

测试变绿即掌握（`Box<int>` 与 `Box<std::string>` 都能存取）。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/templates)
- 本节引入标准：cpp98
- 上一节：函数模板
- 下一节：特化与偏特化
