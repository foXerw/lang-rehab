// 完整可运行示例：照着读。
#include <iostream>
#include <mutex>
#include <thread>
#include <vector>

class SafeCounter {
public:
    void increment() { std::lock_guard<std::mutex> lk(m_); ++count_; }
    int get() const { std::lock_guard<std::mutex> lk(m_); return count_; }
private:
    mutable std::mutex m_;
    int count_ = 0;
};

int main() {
    SafeCounter c;
    std::vector<std::thread> threads;
    for (int i = 0; i < 10; ++i)
        threads.emplace_back([&c]() { for (int j = 0; j < 1000; ++j) c.increment(); });
    for (auto& t : threads) t.join();
    std::cout << c.get() << "\n";   // 10000（mutex 保护，结果正确）
    return 0;
}
