// 动手练习：补完移动构造，让 test.cpp 通过。不要改其余部分。
// 这个类管一个堆 int——有自定义析构，故需按"rule of 5"处理好拷贝/移动。

class Owner {
public:
    explicit Owner(int v) : p_(new int(v)) {}
    ~Owner() { delete p_; }                    // (1/5) 析构

    Owner(const Owner&) = delete;              // (2/5) 拷贝构造：本例禁止
    Owner& operator=(const Owner&) = delete;   // (3/5) 拷贝赋值：本例禁止

    // (4/5) 移动构造：窃取 o 的指针，把 o 置空。
    Owner(Owner&& o) noexcept : p_(nullptr) {
        // TODO: p_ = o.p_; o.p_ = nullptr;
    }

    int value() const { return p_ ? *p_ : -1; }   // 空时返回 -1
private:
    int* p_;
};
