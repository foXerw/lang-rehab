// 完整可运行示例：照着读。
#include <iostream>

constexpr int square(int x) { return x * x; }   // 单 return：cpp11 constexpr 合法

long sum_range(const int* first, const int* last) {
    long s = 0;
    for (const int* p = first; p != last; ++p) s += *p;   // 只读遍历
    return s;
}

int main() {
    constexpr int s = square(6);    // 编译期求值 → 36
    std::cout << s << "\n";

    const int c = 10;               // const：不可改
    // c = 20;                      // 编译错误：const 不可赋值
    std::cout << c << "\n";

    int a[] = {1, 2, 3, 4};
    std::cout << sum_range(a, a + 4) << "\n";   // 10

    // const T*  vs  T* const：
    int x = 1, y = 2;
    const int* p1 = &x;   // 指向 const int：不能通过 p1 改值，但可改指向
    p1 = &y;              // OK：改指向
    int* const p2 = &x;   // const 指针：不能改指向，但可改值
    *p2 = 5;              // OK：改值
    return 0;
}
