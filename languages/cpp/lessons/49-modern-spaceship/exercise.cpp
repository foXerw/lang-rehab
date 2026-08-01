// 动手练习：补完 is_newer，让 test.cpp 通过。不要改 Version。
#include <compare>

struct Version {
    int major;
    int minor;
    auto operator<=>(const Version&) const = default;   // 一次性生成 < <= > >= == !=
};

bool is_newer(const Version& a, const Version& b) {
    // TODO: return a > b;
    return false;   // 占位
}
