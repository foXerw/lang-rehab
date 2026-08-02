// 完整可运行示例：照着读。
#include <iostream>

// inline 函数可安全地在头文件中定义（多翻译单元包含不违反 ODR）。
inline int computed_value() { return 42; }

int main() {
    std::cout << computed_value() << "\n";   // 42

    // 编译模型概要：
    // 1. 预处理：展开 #include / 宏
    // 2. 编译：每个 .cpp（翻译单元）独立编译为目标文件 (.o/.obj)
    // 3. 链接：把多个目标文件 + 库链接成可执行文件
    //
    // ODR（一次定义规则）：每个非 inline 函数/变量在整个程序中只能定义一次。
    // inline 放松了 ODR：允许多翻译单元各有一份相同定义（链接器去重）。
    return 0;
}
