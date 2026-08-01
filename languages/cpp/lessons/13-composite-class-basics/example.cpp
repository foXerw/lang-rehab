// 完整可运行示例：照着读。
#include <iostream>

class Counter {
public:
    Counter() : count_(0) {}            // 构造函数：初始化成员
    void increment() { ++count_; }      // 公有成员函数
    int value() const { return count_; } // const 成员函数：不修改对象
    ~Counter() {                         // 析构函数：对象销毁时调用
        // 在此释放资源（RAII）
    }
private:
    int count_;                          // 私有：外部不能直接访问
};

int main() {
    Counter c;                           // 构造
    c.increment();
    c.increment();
    std::cout << c.value() << "\n";      // 2
    // c.count_ = 99;                    // 编译错误：private 不可访问
    return 0;
}   // c 离开作用域 → 析构函数自动调用
