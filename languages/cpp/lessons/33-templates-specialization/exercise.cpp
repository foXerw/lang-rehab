// 动手练习：补完两个全特化的 name()，让 test.cpp 通过。不要改主模板。
#include <string>

// 主模板：通用类型名 "generic"。
template <typename T>
struct TypeName {
    static std::string name() { return "generic"; }
};

// 全特化：int。
template <>
struct TypeName<int> {
    static std::string name() {
        // TODO: 返回 "int"
        return "";   // 占位
    }
};

// 全特化：double。
template <>
struct TypeName<double> {
    static std::string name() {
        // TODO: 返回 "double"
        return "";   // 占位
    }
};
