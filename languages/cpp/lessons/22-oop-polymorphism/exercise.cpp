// 动手练习：补完 Dog::speak 与 Cat::speak，让 test.cpp 通过。不要改其余部分。
#include <string>

class Animal {
public:
    virtual std::string speak() const { return "..."; }   // 虚函数：允许派生类改写、动态分发
    virtual ~Animal() = default;                          // 虚析构：delete 基类指针时正确链到派生析构
};

class Dog : public Animal {
public:
    std::string speak() const override {                  // override（C++11）：显式标注改写
        // TODO: 返回 "Woof"
        return "";   // 占位
    }
};

class Cat : public Animal {
public:
    std::string speak() const override {
        // TODO: 返回 "Meow"
        return "";   // 占位
    }
};

// 给定：通过基类引用调用 speak——传入派生对象时，会分发到派生版本（多态）。
inline std::string call(const Animal& a) { return a.speak(); }
