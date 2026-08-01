// 完整可运行示例：照着读。
// 注意：这里用普通 C++ 编译。如果用 C++20 模块，上面的代码会拆成：
//   math.ixx:  export module math; export int square(int x) { return x*x; }
//   main.cpp:  import math; int main() { ... }
// 模块的优势：无需头文件包含、编译更快、无宏污染、可控制导出。
#include <iostream>

int square(int x) { return x * x; }

int main() {
    std::cout << square(5) << "\n";   // 25
    return 0;
}
