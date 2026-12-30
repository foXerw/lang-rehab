# thread 基础

## 学习目标
- 用 `std::thread` 启动新线程执行函数/lambda。
- 用 `join()` 等待线程完成；理解线程生命周期。

## 精读

**创建与等待**：

```cpp
#include <thread>

int x = 0;
std::thread t([&x]() { x = 42; });   // 在新线程里执行 lambda
t.join();                              // 阻塞，直到线程完成
// 此处 x == 42，线程已安全结束
```

**join 的意义**：`std::thread` 析构前**必须** `join()` 或 `detach()`，否则程序终止（`std::terminate`）。join 保证线程完成后主线程继续。

**多线程并行**：可同时启动多个线程。

```cpp
std::thread t1(work1);
std::thread t2(work2);
t1.join();
t2.join();
```

## 常见坑
- **忘记 join/detach**：`std::thread` 析构时如果仍 `joinable`，程序终止。
- **引用局部变量悬空**：lambda 按引用捕获局部，但线程可能比局部活得久（如 `detach` 后）。join 场景下局部在 join 前不死，安全。
- **共享数据的竞争**：多线程读写同一变量需同步（mutex/atomic），否则数据竞争是 UB。下一节学。

## 动手
打开 `exercise.cpp`，按 `// TODO` 在新线程中设值并 join，然后：

```bash
python rehab.py run --lang cpp 43-concurrency-thread
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/thread)
- 本节引入标准：cpp11
- 下一节：mutex / lock_guard / lock
