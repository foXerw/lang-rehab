// 动手练习：补完移动构造，让 test.cpp 通过。不要改其余部分。

class Buffer {
public:
    explicit Buffer(int n) : data_(new int[n]), size_(n) {}
    ~Buffer() { delete[] data_; }

    // 移动构造：窃取 o 的资源，并把 o 置空（noexcept 利于 vector 扩容等场景）。
    Buffer(Buffer&& o) noexcept : data_(nullptr), size_(0) {
        // TODO: data_ = o.data_; size_ = o.size_;
        //       o.data_ = nullptr; o.size_ = 0;
    }

    int size() const { return size_; }
private:
    int* data_;
    int  size_;
};
