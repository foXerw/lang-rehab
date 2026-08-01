// 完整可运行示例：照着读。
#include <iostream>
#include <string>
#include <vector>
#include <memory>

class Animal {
public:
    virtual std::string speak() const { return "..."; }
    virtual ~Animal() = default;                 // 多态基类务必虚析构
};

class Dog : public Animal {
public:
    std::string speak() const override { return "Woof"; }
};

class Cat : public Animal {
public:
    std::string speak() const override { return "Meow"; }
};

std::string call(const Animal& a) { return a.speak(); }   // 一份代码，多种行为

int main() {
    std::vector<std::unique_ptr<Animal>> zoo;    // 用基类指针管各种派生对象
    zoo.push_back(std::make_unique<Dog>());
    zoo.push_back(std::make_unique<Cat>());
    for (const auto& p : zoo) std::cout << call(*p) << "\n";   // Woof / Meow（动态分发）
    return 0;
}
