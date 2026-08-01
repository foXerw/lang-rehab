// 完整可运行示例：照着读。
#include <iostream>
#include <future>

std::future<int> async_double(int v) {
    return std::async(std::launch::async, [](int x) { return x * 2; }, v);
}

int main() {
    auto f = async_double(21);    // 异步启动
    std::cout << f.get() << "\n"; // 42（阻塞等待结果）
    return 0;
}
