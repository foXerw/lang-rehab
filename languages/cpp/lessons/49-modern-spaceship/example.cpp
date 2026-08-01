// 完整可运行示例：照着读。
#include <iostream>
#include <compare>

struct Version {
    int major;
    int minor;
    auto operator<=>(const Version&) const = default;   // 一行搞定所有比较
};

bool is_newer(const Version& a, const Version& b) { return a > b; }

int main() {
    Version v1{2, 0}, v2{1, 5};
    std::cout << std::boolalpha;
    std::cout << is_newer(v1, v2) << "\n";   // true
    std::cout << (v1 == v2) << "\n";         // false（<=> 自动生成 ==）
    std::cout << (v1 != v2) << "\n";         // true
    return 0;
}
