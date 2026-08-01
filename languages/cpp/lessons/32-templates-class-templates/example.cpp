// 完整可运行示例：照着读。
#include <iostream>
#include <string>

template <typename T>
class Box {
public:
    explicit Box(T v) : value_(v) {}
    T get() const { return value_; }
private:
    T value_;
};

int main() {
    Box<int> bi(42);                 // 用 int 实例化
    std::cout << bi.get() << "\n";   // 42
    Box<std::string> bs("hi");       // 用 std::string 实例化
    std::cout << bs.get() << "\n";   // hi
    return 0;
}
