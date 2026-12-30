# 封装与不变式

## 学习目标
- 用 `private` 数据 + `public` 方法把状态藏起来（封装）。
- 理解**不变式**：类承诺始终成立的条件（如余额 ≥ 0），用方法守住它。

## 精读

**封装**：数据私有，外部只能通过公有方法访问/修改。这样类能控制"什么操作合法"，从而维持不变式。

```cpp
class BankAccount {
public:
    void deposit(int amount) { balance_ += amount; }
    bool withdraw(int amount) {
        if (amount > balance_) return false;   // 拒绝破坏不变式的操作
        balance_ -= amount;
        return true;
    }
    int balance() const { return balance_; }
private:
    int balance_;   // 外部不能直接 balance_ = -1000
};
```

**不变式**：例如"余额始终 ≥ 0"。把数据私有 + 在每个会改状态的方法里校验，就能保证它永远成立——调用方无论怎么用都不会破坏。

## 常见坑
- **public 数据破坏不变式**：`public: int balance_;` 让外部能任意改，不变式形同虚设。数据默认私有。
- **setter 不校验**：`void set_balance(int b) { balance_ = b; }` 没校验，照样能写负数——校验逻辑放在改状态的方法里。
- **const 正确性**：不改对象的方法（如 `balance()`）应标 `const`，让 `const BankAccount` 也能查余额。

## 动手
打开 `exercise.cpp`，按 `// TODO` 补完 `deposit`/`withdraw`/`balance`（withdraw 要守住"不可透支"），然后：

```bash
python rehab.py run --lang cpp 20-oop-encapsulation
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/classes)
- 本节引入标准：cpp98
- 下一节：继承
