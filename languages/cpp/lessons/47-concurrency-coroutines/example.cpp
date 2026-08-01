// 完整可运行示例：照着读。
#include <iostream>
#include <coroutine>
#include <utility>

struct Task {
    struct promise_type {
        Task get_return_object() {
            return Task{std::coroutine_handle<promise_type>::from_promise(*this)};
        }
        std::suspend_never initial_suspend() noexcept { return {}; }
        std::suspend_always final_suspend() noexcept { return {}; }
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

Task double_task(int v) { co_return v * 2; }

int main() {
    auto t = double_task(21);
    std::cout << t.get() << "\n";   // 42
    return 0;
}
