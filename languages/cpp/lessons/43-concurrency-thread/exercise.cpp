// 动手练习：补完 set_in_thread，让 test.cpp 通过。不要改签名。
#include <thread>

// 在新线程中把 *out 设为 v，然后 join（等待线程完成）。
void set_in_thread(int* out, int v) {
    // TODO: std::thread t([out, v]() { *out = v; });
    //       t.join();
}
