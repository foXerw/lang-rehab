# 原子操作与内存序

## 学习目标
- 用 `std::atomic<T>` 做无锁原子操作（`fetch_add`/`load`/`store`）。
- 理解无锁并发为何比 mutex 更轻量。

## 精读

**原子操作**：不可中断的读-改-写。多线程同时执行也不会竞争（硬件保证）。

```cpp
#include <atomic>

std::atomic<int> a(10);
a.fetch_add(5);    // 原子地加 5，返回旧值 10
a.load();          // 15（原子读）
a.store(0);        // 原子写
```

**fetch_add 返回旧值**：先返回当前值，再加 delta。这是 RMW（Read-Modify-Write）操作。

**为何不用 mutex？** `atomic` 通常映射到单条 CPU 指令（如 `LOCK XADD`），比 mutex 加锁/解锁快得多，适合简单计数器/标志。

**内存序**：默认 `memory_order_seq_cst`（顺序一致，最强保证）。可放松到 `acquire/release` 提升性能（进阶）。

## 常见坑
- **非原子读写是数据竞争**：普通 `int` 多线程并发改是 UB；用 `std::atomic`。
- **fetch_add 返回旧值**：不是新值——容易混淆。
- **atomic 不是万能锁**：复杂的多变量一致性仍需 mutex。

## 动手
打开 `exercise.cpp`，按 `// TODO` 用 `fetch_add` 返回旧值，然后：

```bash
python rehab.py run --lang cpp 46-concurrency-atomics
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/thread)
- 本节引入标准：cpp11
- 上一节：async / future / promise
- 下一节：协程 coroutines
