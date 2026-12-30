# mutex / lock_guard / lock

## 学习目标
- 用 `std::mutex` + `std::lock_guard` 保护共享数据，消除数据竞争。
- 理解 RAII 式锁管理（自动加锁/解锁）。

## 精读

**问题**：多线程同时读写同一变量 → 数据竞争（UB）。**对策**：用 mutex 保证同一时刻只有一个线程进入临界区。

```cpp
#include <mutex>

class SafeCounter {
public:
    void increment() {
        std::lock_guard<std::mutex> lk(m_);   // 构造时加锁
        ++count_;                              // 临界区：安全
    }                                          // lk 析构时自动解锁（RAII）
    int get() const {
        std::lock_guard<std::mutex> lk(m_);
        return count_;
    }
private:
    mutable std::mutex m_;   // mutable：const 方法也能锁
    int count_ = 0;
};
```

**lock_guard**：RAII 包装——构造加锁、析构解锁。即使临界区抛异常也能解锁（异常安全）。

**`mutable`**：`get()` 是 `const` 方法但需要锁住 `m_`（锁操作会修改 mutex 状态），故 `m_` 声明为 `mutable`。

## 常见坑
- **忘加锁 → 数据竞争**：共享数据不加保护，多线程并发修改是 UB（结果不确定/崩溃）。
- **忘记 `mutable`**：`const` 方法里锁 `mutex` 时，`mutex` 不是 `mutable` → 编译错误。
- **死锁**：持有一把锁时再去获取另一把，若顺序不当会死锁。可用 `std::scoped_lock` 同时锁多把。

## 动手
打开 `exercise.cpp`，按 `// TODO` 用 `lock_guard` 保护 `increment`/`get`，然后：

```bash
python rehab.py run --lang cpp 44-concurrency-mutex
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/thread)
- 本节引入标准：cpp11
- 上一节：thread 基础
- 下一节：async / future / promise
