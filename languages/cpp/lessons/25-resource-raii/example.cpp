// 完整可运行示例：照着读。
#include <iostream>

class Tracker {
public:
    Tracker()  { ++live_; }               // 构造 = 获取资源（计数 +1）
    ~Tracker() { --live_; }               // 析构 = 释放资源（计数 -1）
    static int live() { return live_; }
private:
    static int live_;
};
int Tracker::live_ = 0;

int main() {
    std::cout << Tracker::live() << "\n";   // 0
    {
        Tracker a;
        Tracker b;
        std::cout << Tracker::live() << "\n";   // 2
    }                                       // a、b 离开作用域 → 各自析构
    std::cout << Tracker::live() << "\n";   // 0（自动释放）
    return 0;
}
