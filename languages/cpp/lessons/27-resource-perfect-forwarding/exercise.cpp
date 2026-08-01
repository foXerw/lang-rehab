// 动手练习：补完 forward_to_target，让 test.cpp 通过。不要改其余部分。
#include <utility>

int target(const int&) { return 1; }   // 左值版本
int target(int&&)      { return 2; }   // 右值版本

// 完美转发：实参是左值就保持左值、是右值就保持右值。
template <typename T>
int forward_to_target(T&& arg) {
    // TODO: return target(std::forward<T>(arg));
    return 0;   // 占位
}
