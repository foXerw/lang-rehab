// 动手练习：补完 Dog::speak，让 test.cpp 通过。不要改其余部分。
#include <string>

class Animal {
public:
    explicit Animal(std::string name) : name_(name) {}
    std::string name() const { return name_; }
    std::string speak() const { return "..."; }   // 基类通用叫声
protected:
    std::string name_;                            // protected：派生类可直接访问
};

class Dog : public Animal {                       // IS-A：Dog 是一种 Animal
public:
    explicit Dog(std::string name) : Animal(name) {}   // 调用基类构造函数
    std::string speak() const {
        // TODO: 返回 "Woof"
        return "";   // 占位
    }
};
