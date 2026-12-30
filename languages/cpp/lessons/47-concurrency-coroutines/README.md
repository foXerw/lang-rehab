# 协程 coroutines

## 学习目标
- 理解 C++20 **协程**：可暂停、可恢复的函数。
- 会用 `co_return` 返回值；认识 `promise_type` 的角色。

## 精读

**协程**：用 `co_return` / `co_await` / `co_yield` 的函数。编译器把它编译成一个**状态机**——可在某处暂停、稍后恢复。

```cpp
Task double_task(int v) {
    co_return v * 2;    // 设置返回值并结束
}

auto t = double_task(21);
t.get();    // 42
```

**promise_type**：协程的"控制接口"——编译器调它的方法来管理协程的生命期：
- `get_return_object()`：构造返回给调用者的对象（`Task`）。
- `initial_suspend()`：启动时是否暂停（`suspend_never` = 立即执行）。
- `final_suspend()`：结束时是否暂停（`suspend_always` = 保持帧，让 `Task` 析构销毁）。
- `return_value(v)`：`co_return` 时调，存值。
- `unhandled_exception()`：协程内抛异常时调。

本课的 `Task` 是一个"急切"协程——立即执行、存值、保持帧供查询。

## 常见坑
- **需要 promise_type**：编译器要求返回类型有嵌套 `promise_type`，否则不算协程。
- **帧的生命期**：`final_suspend` 返回 `suspend_always` 让帧保持，由 `Task` 析构销毁；返回 `suspend_never` 则帧自动销毁（`Task` 不能再 destroy）。
- **协程不是线程**：协程在调用它的线程上执行（除非用 await 切换）；它是**协作式**的（自己 yield/await 才让出）。

## 动手
打开 `exercise.cpp`，按 `// TODO` 让 `double_task` 用 `co_return v * 2`，然后：

```bash
python rehab.py run --lang cpp 47-concurrency-coroutines
```

测试变绿即掌握（`Task` 已给定，只写协程体）。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/thread)
- 本节引入标准：cpp20
- 上一节：原子操作与内存序
