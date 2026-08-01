// 完整可运行示例：照着读。
#include <iostream>

class A {
public:
    int value() const { return 42; }
};

class B : virtual public A {};          // 虚继承：B、C 共享同一个 A
class C : virtual public A {};

class D : public B, public C {          // 菱形：D 同时是 B 和 C
public:
    int from_a() const { return value(); }   // 虚继承下只有一个 A，无二义
};

int main() {
    D d;
    std::cout << d.from_a() << "\n";    // 42
    std::cout << d.value() << "\n";     // 42（无二义）
    return 0;
}
