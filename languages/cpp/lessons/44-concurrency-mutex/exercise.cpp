// 动手练习：补完 increment/get，让 test.cpp 通过。不要改其余部分。
#include <mutex>

class SafeCounter {
public:
    void increment() {
        // TODO: std::lock_guard<std::mutex> lk(m_); ++count_;
    }
    int get() const {
        // TODO: std::lock_guard<std::mutex> lk(m_); return count_;
        return 0;   // 占位
    }
private:
    mutable std::mutex m_;   // mutable：const 方法也能锁
    int count_ = 0;
};
