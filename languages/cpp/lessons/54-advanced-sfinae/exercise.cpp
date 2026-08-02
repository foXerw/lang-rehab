// 动手练习：补完 describe，让 test.cpp 通过。不要改签名。
#include <string>
#include <type_traits>

// 用 if constexpr 在编译期按类型分支：整数返回 "integral"，其他返回 "other"。
template <typename T>
std::string describe() {
    // TODO: if constexpr (std::is_integral_v<T>) return "integral";
    //       else return "other";
    return "";   // 占位
}
