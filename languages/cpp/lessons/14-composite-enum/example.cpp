// 完整可运行示例：照着读。
#include <iostream>
#include <string_view>

enum class Color { Red, Green, Blue };   // 作用域枚举：必须写 Color::Red，不隐式转 int

std::string_view color_name(Color c) {
    switch (c) {
        case Color::Red:   return "red";
        case Color::Green: return "green";
        case Color::Blue:  return "blue";
    }
    return "?";
}

int main() {
    Color c = Color::Green;
    std::cout << color_name(c) << "\n";        // green

    // enum class 不隐式转 int，需要 static_cast：
    int n = static_cast<int>(Color::Blue);
    std::cout << n << "\n";                    // 2
    return 0;
}
