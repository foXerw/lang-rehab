// 完整可运行示例：照着读。
#include <iostream>

class Owner {
public:
    explicit Owner(int v) : p_(new int(v)) {}
    ~Owner() { delete p_; }                       // 1/5：析构释放

    Owner(const Owner&) = delete;                 // 2/5：拷贝构造（本例禁用）
    Owner& operator=(const Owner&) = delete;      // 3/5：拷贝赋值（禁用）

    Owner(Owner&& o) noexcept : p_(nullptr) {     // 4/5：移动构造
        p_ = o.p_; o.p_ = nullptr;
    }
    Owner& operator=(Owner&& o) noexcept {        // 5/5：移动赋值
        if (this != &o) { delete p_; p_ = o.p_; o.p_ = nullptr; }
        return *this;
    }
    int value() const { return p_ ? *p_ : -1; }
private:
    int* p_;
};

int main() {
    Owner a(42);
    Owner b(std::move(a));         // 移动构造
    std::cout << b.value() << "\n";   // 42
    std::cout << a.value() << "\n";   // -1（已空）
    return 0;
}
