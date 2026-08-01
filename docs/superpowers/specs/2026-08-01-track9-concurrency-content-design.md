# Track 9「并发」课程内容 设计文档

- 日期：2026-08-01
- 状态：设计获批，转入实现
- 范围：C++ Track 9 的 5 节课；复用既定 5 文件契约

## 1. 五节课

| # | 目录 / id | 标准 | 前置 | 练习题 |
|---|---|---|---|---|
| 43 | `43-concurrency-thread` / `cpp/concurrency/thread` | cpp11 | `cpp/funcs/lambda` | `void set_in_thread(int* out, int v)`：启动线程写 `*out=v` 后 join |
| 44 | `44-concurrency-mutex` / `cpp/concurrency/mutex` | cpp11 | `cpp/concurrency/thread` | `class SafeCounter`：`mutable std::mutex m_`、`increment()`/`get() const` 用 `lock_guard` |
| 45 | `45-concurrency-async-future` / `cpp/concurrency/async-future` | cpp11 | `cpp/concurrency/thread` | `std::future<int> async_double(int v)`：`std::async(launch::async, [](int){return v*2;}, v)` |
| 46 | `46-concurrency-atomics` / `cpp/concurrency/atomics` | cpp11 | `cpp/concurrency/thread` | `int atomic_add(std::atomic<int>* c, int delta)`：`fetch_add` 返回旧值 |
| 47 | `47-concurrency-coroutines` / `cpp/concurrency/coroutines` | cpp20 | `cpp/concurrency/async-future` | 给定 `struct Task{promise_type...}`；`Task double_task(int v)` co_return v*2 |

## 2. 关键点（并发易踩）

- 43：`std::thread t(lambda); t.join();` —— join 前不要让 lambda 引用的局部出作用域。
- 44：`lock_guard<mutex>` RAII 自动解锁；`mutable std::mutex` 让 `const` 方法也能锁。
- 45：`std::async` 返回 future；`future::get()` 阻塞等结果；RED 占位用 `promise<int>`+`set_value(0)` 返回合法 future。
- 46：`fetch_add(delta)` 原子地加并返回旧值；`load()/store()` 原子读写。
- 47：C++20 协程需 `promise_type`（给定）；`initial_suspend→suspend_never`（立即执行）、`final_suspend→suspend_always`（保持帧给 Task 析构销毁）；`co_return` 设值。

## 3. 验证（每节）

写 5 文件 → 填 exercise → 先 `cmake -S languages/cpp -B languages/cpp/build` 显式 reconfigure → `cmake --build --config Release` → `ctest -R "^<dir>$"` GREEN → 还原 RED → 重建 + 跑 example → 提交。

## 4. 站点同步（5 节后）

`site/cpp.html`：5 条 `data-status` planned→available。`track site` 重生成。`catalog-check` 退出 0、pytest 56 全绿。提交。

## 5. 决策记录

1. 范围：Track 9 全 5 节。
2. thread 前置取 `cpp/funcs/lambda`（线程函数用 lambda）。
3. 协程的 `Task` 类型（含 promise_type）作为给定代码；学生只写协程体。
4. 生产方式：控制器直接生产 + 构建验证。
