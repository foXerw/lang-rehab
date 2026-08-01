// 完整可运行示例：照着读。
#include <iostream>

int* make_int(int v) { return new int(v); }     // 堆上分配一个 int

int* make_array(int n, int init) {
    int* a = new int[n];                         // 堆上分配数组
    for (int i = 0; i < n; ++i) a[i] = init;
    return a;
}

int main() {
    int* p = make_int(42);
    std::cout << *p << "\n";
    delete p;                                    // 单对象用 delete

    int* a = make_array(3, 7);
    std::cout << a[0] << " " << a[1] << " " << a[2] << "\n";
    delete[] a;                                  // 数组用 delete[]

    // 现代 C++：优先智能指针（unique_ptr / shared_ptr，见 resource track），
    // 让析构自动释放内存，避免裸 new/delete 的泄漏风险。
    return 0;
}
