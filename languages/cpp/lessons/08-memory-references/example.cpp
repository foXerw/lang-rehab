// 完整可运行示例：照着读。
#include <iostream>

void increment(int& x) { ++x; }                       // 引用：直接改实参

int& larger(int& a, int& b) { return a >= b ? a : b; } // 返回较大者的引用

int main() {
    int v = 5;
    increment(v);
    std::cout << v << "\n";                 // 6（实参被修改）

    int a = 3, b = 9;
    larger(a, b) = 100;                     // 给较大者（b）赋值
    std::cout << a << " " << b << "\n";      // 3 100
    return 0;
}
