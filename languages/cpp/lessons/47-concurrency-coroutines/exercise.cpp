// 动手练习：补完 double_task，让 test.cpp 通过。不要改 Task。
#include <coroutine>
#include <utility>

// 简易协程返回类型（给定）。
struct Task {
    struct promise_type {
        Task get_return_object() {
            return Task{std::coroutine_handle<promise_type>::from_promise(*this)};
        }
        std::suspend_never initial_suspend() noexcept { return {}; }  // 立即执行
        std::suspend_always final_suspend() noexcept { return {}; }   // 保持帧给 Task 析构销毁
        void return_value(int v) { value = v; }
        void unhandled_exception() {}
        int value = 0;
    };
    std::coroutine_handle<promise_type> handle;
    explicit Task(std::coroutine_handle<promise_type> h) : handle(h) {}
    ~Task() { if (handle) handle.destroy(); }
    Task(const Task&) = delete;
    Task& operator=(const Task&) = delete;
    int get() const { return handle.promise().value; }
};

// 协程：计算 v*2 并返回。
Task double_task(int v) {
    // TODO: co_return v * 2;
    co_return 0;   // 占位
}
