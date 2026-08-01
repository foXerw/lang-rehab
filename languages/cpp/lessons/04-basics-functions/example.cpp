// 完整可运行示例：照着读。
#include <iostream>
#include <string>

int add(int a, int b) { return a + b; }

void triple(int& x) { x *= 3; }  // 引用：直接修改调用方的变量

std::string greet(const std::string& name, const std::string& greeting = "Hello") {
    return greeting + ", " + name;
}

// 重载：同名函数，参数不同。
void show(int x) { std::cout << "int: " << x << "\n"; }
void show(const std::string& s) { std::cout << "str: " << s << "\n"; }

int main() {
    std::cout << add(2, 3) << "\n";

    int v = 7;
    triple(v);  // 按引用传入，v 被修改
    std::cout << "v = " << v << "\n";

    std::cout << greet("Ada") << "\n";          // 用默认 greeting
    std::cout << greet("Ada", "Hi") << "\n";    // 覆盖默认

    show(42);
    show("hi");
    return 0;
}
