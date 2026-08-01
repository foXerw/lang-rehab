// 完整可运行示例：照着读。
#include <iostream>
#include <string>
#include <regex>

bool is_digits(const std::string& s) {
    return std::regex_match(s, std::regex("^[0-9]+$"));   // 全串匹配
}

int main() {
    std::cout << std::boolalpha;
    std::cout << is_digits("123") << "\n";     // true
    std::cout << is_digits("abc") << "\n";     // false

    // regex_search：搜索子串（不要求全匹配）
    std::string text = "phone: 123-4567";
    std::smatch m;
    if (std::regex_search(text, m, std::regex("\\d{3}-\\d{4}"))) {
        std::cout << m[0] << "\n";             // 123-4567
    }
    return 0;
}
