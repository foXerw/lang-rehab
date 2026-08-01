// 完整可运行示例：照着读。
#include <iostream>
#include <functional>   // std::function

int dbl(int x) { return x * 2; }

int apply(int (*f)(int), int x) { return f(x); }   // 通过函数指针调用

int main() {
    int (*fp)(int) = dbl;            // 函数指针：指向 dbl
    std::cout << fp(21) << "\n";     // 42

    std::cout << apply(dbl, 21) << "\n";   // 42（函数名退化为指针）

    std::function<int(int)> g = dbl; // std::function：更通用的可调用对象包装
    std::cout << g(21) << "\n";      // 42
    return 0;
}
