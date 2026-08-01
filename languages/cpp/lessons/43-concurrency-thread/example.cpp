// 完整可运行示例：照着读。
#include <iostream>
#include <thread>

void set_in_thread(int* out, int v) {
    std::thread t([out, v]() { *out = v; });   // 启动线程
    t.join();                                    // 等待完成
}

int main() {
    int x = 0;
    set_in_thread(&x, 42);
    std::cout << x << "\n";   // 42

    // 直接启动两个线程
    int a = 0, b = 0;
    std::thread t1([&]() { a = 1; });
    std::thread t2([&]() { b = 2; });
    t1.join();
    t2.join();
    std::cout << a << " " << b << "\n";   // 1 2
    return 0;
}
