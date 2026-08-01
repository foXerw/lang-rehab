// 动手练习：补完 derived_value_or_zero，让 test.cpp 通过。不要改其余部分。

class Base {
public:
    virtual ~Base() = default;          // 多态基类（RTTI / dynamic_cast 必需）
};

class Derived : public Base {
public:
    int derived_value() const { return 7; }
};

// 用 dynamic_cast 判断 p 是否指向 Derived：是则返回其 derived_value，否则 0。
int derived_value_or_zero(const Base* p) {
    // TODO: const Derived* d = dynamic_cast<const Derived*>(p);
    //       return d ? d->derived_value() : 0;
    return 0;   // 占位
}
