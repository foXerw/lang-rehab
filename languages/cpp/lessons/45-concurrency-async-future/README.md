# async / future / promise

## 学习目标
- 用 `std::async` 异步执行任务，用 `std::future` 获取结果。
- 理解 promise/future 的生产者-消费者模型。

## 精读

**std::async**：启动一个异步任务（可能在新线程），返回 `std::future<T>` 持有结果。

```cpp
#include <future>

std::future<int> async_double(int v) {
    return std::async(std::launch::async, [](int x) { return x * 2; }, v);
}

auto f = async_double(21);
f.get();    // 42 —— 阻塞，直到异步任务完成并返回结果
```

**future::get()**：阻塞等待结果；只能调一次（之后 future 变空）。

**promise/future 对**：`promise<T>` 是写入端（`set_value`），`future<T>` 是读取端（`get`）。`std::async` 内部就是用 promise/future 实现的。

## 常见坑
- **get() 只能调一次**：第二次 `get()` 是 UB。
- **launch 策略**：`std::launch::async`（立即新线程）vs `std::launch::deferred`（延迟到 get 时同步执行）。默认可能任选；要确保异步用 `launch::async`。
- **future 析构会等待**：`std::async` 返回的 future 在析构时会阻塞（等异步任务完成）——别忽略返回值。

## 动手
打开 `exercise.cpp`，按 `// TODO` 用 `std::async` 异步计算 v*2，然后：

```bash
python rehab.py run --lang cpp 45-concurrency-async-future
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/thread)
- 本节引入标准：cpp11
- 上一节：mutex / lock_guard / lock
- 下一节：原子操作与内存序
