// 完整可运行示例：照着读。
#include <iostream>
#include <string>
#include <string_view>

int count_char(std::string_view s, char c) {
    int n = 0;
    for (char ch : s) if (ch == c) ++n;    // range-for 只读遍历
    return n;
}

int main() {
    std::string name = "banana";
    std::string_view sv = name;            // 非拥有只读视图：不拷贝、不管理生命期
    std::cout << count_char(sv, 'a') << "\n";      // 3
    std::cout << count_char("hello", 'l') << "\n"; // 2（字面量隐式转 string_view）
    return 0;
}
