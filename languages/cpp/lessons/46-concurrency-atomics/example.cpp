// 完整可运行示例：照着读。
#include <iostream>
#include <atomic>
#include <thread>
#include <vector>

int atomic_add(std::atomic<int>* counter, int delta) {
    return counter->fetch_add(delta);   // 原子加，返回旧值
}

int main() {
    std::atomic<int> counter(0);
    std::vector<std::thread> threads;
    for (int i = 0; i < 10; ++i)
        threads.emplace_back([&counter]() { for (int j = 0; j < 1000; ++j) counter.fetch_add(1); });
    for (auto& t : threads) t.join();
    std::cout << counter.load() << "\n";   // 10000（原子操作，无竞争）
    return 0;
}
