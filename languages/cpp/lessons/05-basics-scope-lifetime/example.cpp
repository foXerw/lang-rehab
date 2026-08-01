// 完整可运行示例：照着读。
#include <iostream>

// static 局部计数器：只初始化一次，跨调用保持值。
int next_id() {
    static int counter = 0;
    return ++counter;
}

int main() {
    std::cout << next_id() << " " << next_id() << " " << next_id() << "\n";  // 1 2 3

    // 块作用域：x 只在内层花括号里可见、存活；出块即销毁。
    {
        int x = 10;
        std::cout << "inner x = " << x << "\n";
    }
    // 此处 x 已不存在——名字只在自己的作用域内可见。

    int x = 99;  // 外层的 x，与内层那个 x 互不相干（不同作用域）
    std::cout << "outer x = " << x << "\n";

    return 0;
}
