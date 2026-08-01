// 完整可运行示例：照着读。
#include <iostream>

int value_at(const int* p) { return *p; }  // 解引用

int sum_array(const int* a, int n) {
    int s = 0;
    for (int i = 0; i < n; ++i) s += a[i];   // a[i] 等价于 *(a + i)
    return s;
}

int main() {
    int x = 42;
    int* p = &x;                 // 取址：p 指向 x
    std::cout << *p << "\n";     // 解引用 → 42
    *p = 99;                     // 通过指针写入
    std::cout << x << "\n";      // 99（x 被改）

    int* q = nullptr;            // 空指针：合法，但不要解引用
    (void)q;

    int a[] = {1, 2, 3};
    std::cout << sum_array(a, 3) << "\n";   // 6（指针遍历数组）
    return 0;
}
