// 动手练习：补完 async_double，让 test.cpp 通过。不要改签名。
#include <future>

// 异步计算 v*2 并返回 future。
std::future<int> async_double(int v) {
    // TODO: return std::async(std::launch::async, [](int x) { return x * 2; }, v);
    std::promise<int> p;
    p.set_value(0);           // 占位：返回一个值为 0 的合法 future
    return p.get_future();
}
