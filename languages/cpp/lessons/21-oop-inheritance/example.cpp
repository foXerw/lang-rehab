// 完整可运行示例：照着读。
#include <iostream>
#include <string>

class Animal {
public:
    explicit Animal(std::string name) : name_(name) {}
    std::string name() const { return name_; }
    std::string speak() const { return "..."; }
protected:
    std::string name_;
};

class Dog : public Animal {            // 派生类：复用 Animal 的接口与数据
public:
    explicit Dog(std::string name) : Animal(name) {}   // 先构造基类部分
    std::string speak() const { return "Woof"; }       // 覆盖（隐藏）基类版本
};

int main() {
    Dog d("Rex");
    std::cout << d.name() << " says " << d.speak() << "\n";   // Rex says Woof
    return 0;
}
