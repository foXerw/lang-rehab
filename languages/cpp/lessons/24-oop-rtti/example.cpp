// 完整可运行示例：照着读。
#include <iostream>
#include <typeinfo>

class Base {
public:
    virtual ~Base() = default;          // 多态基类
};

class Derived : public Base {
public:
    int derived_value() const { return 7; }
};

int derived_value_or_zero(const Base* p) {
    const Derived* d = dynamic_cast<const Derived*>(p);   // 安全向下转型
    return d ? d->derived_value() : 0;                     // 失败返回 nullptr
}

int main() {
    Derived d;
    Base b;
    std::cout << derived_value_or_zero(&d) << "\n";   // 7
    std::cout << derived_value_or_zero(&b) << "\n";   // 0

    std::cout << typeid(d).name() << "\n";            // 类型信息（编译器相关名字）
    return 0;
}
