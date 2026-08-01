// 完整可运行示例：照着读。
#include <iostream>
#include <utility>   // std::move

class Buffer {
public:
    explicit Buffer(int n) : data_(new int[n]), size_(n) {}
    ~Buffer() { delete[] data_; }

    Buffer(const Buffer&) = delete;                 // 禁拷贝（演示：只允许移动）
    Buffer& operator=(const Buffer&) = delete;

    Buffer(Buffer&& o) noexcept : data_(nullptr), size_(0) {
        data_ = o.data_;   size_ = o.size_;          // 窃取
        o.data_ = nullptr; o.size_ = 0;              // 源置空
    }
    int size() const { return size_; }
private:
    int* data_;
    int  size_;
};

int main() {
    Buffer a(10);
    Buffer b(std::move(a));          // std::move 把 a 转成右值，触发移动构造
    std::cout << b.size() << "\n";   // 10
    std::cout << a.size() << "\n";   // 0
    return 0;
}
