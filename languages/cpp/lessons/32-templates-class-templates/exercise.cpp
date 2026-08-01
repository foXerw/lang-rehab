// 动手练习：补完 get，让 test.cpp 通过。不要改其余部分。
#include <string>

template <typename T>
class Box {
public:
    explicit Box(T v) : value_(v) {}
    T get() const {
        // TODO: return value_;
        return T{};   // 占位
    }
private:
    T value_;
};
