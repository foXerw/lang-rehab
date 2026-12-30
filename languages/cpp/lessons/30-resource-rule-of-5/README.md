# 三/五/零法则

## 学习目标
- 理解 **rule of 5**：管资源的类通常需要自定义析构、拷贝构造、拷贝赋值、移动构造、移动赋值。
- 理解 **rule of 0**：优先用 RAII 成员，让编译器生成的特殊函数就够用。

## 精读

**rule of 5**：若你为某类自定义了析构（说明它管资源），编译器默认生成的拷贝/移动往往不对（浅拷贝 → 双删）。这时通常要自己写（或 `=delete`）这五个：

1. 析构 `~T()`
2. 拷贝构造 `T(const T&)`
3. 拷贝赋值 `T& operator=(const T&)`
4. 移动构造 `T(T&&)`
5. 移动赋值 `T& operator=(T&&)`

```cpp
class Owner {
    int* p_;
public:
    explicit Owner(int v) : p_(new int(v)) {}
    ~Owner() { delete p_; }                 // 1
    Owner(const Owner&) = delete;           // 2（本例禁拷贝）
    Owner& operator=(const Owner&) = delete;// 3
    Owner(Owner&& o) noexcept : p_(o.p_) { o.p_ = nullptr; }  // 4
    // 5 同理...
};
```

**rule of 0**：把资源交给 RAII 成员（`std::vector`、`std::unique_ptr`、`std::string`…），类自己就**不需要**写任何这五个——编译器生成的会正确地逐成员转发。这是现代首选。

## 常见坑
- **有自定义析构却用默认拷贝**：浅拷贝指针 → 两个对象指向同一块 → 析构双删（UB）。
- **写了析构忘了移动**：没有移动 ctor 时，传值会退化成拷贝（若拷贝被禁则编译失败）。
- **能用 rule of 0 就别 rule of 5**：手写五个易错；优先用标准 RAII 类型当成员。

## 动手
打开 `exercise.cpp`，按 `// TODO` 在移动构造里窃取 `o.p_` 并置空 `o`（让 rule of 5 完整、析构不双删），然后：

```bash
python rehab.py run --lang cpp 30-resource-rule-of-5
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/memory)
- 本节引入标准：cpp11
- 上一节：异常与异常安全等级
