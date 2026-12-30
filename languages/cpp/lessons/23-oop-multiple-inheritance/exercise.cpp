// 动手练习：补完 D::from_a，让 test.cpp 通过。不要改其余部分（尤其 virtual 继承）。

class A {
public:
    int value() const { return 42; }   // 给定
};

class B : virtual public A {};         // 虚继承 A：合并共享基类
class C : virtual public A {};

class D : public B, public C {         // 多继承
public:
    int from_a() const {
        // TODO
        return 0;   // 占位
    }
};
