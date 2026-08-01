// 动手练习：补完成员函数，让 test.cpp 通过。不要改类定义的其余部分。

class Counter {
public:
    Counter() : count_(0) {}      // 构造函数：成员初始化列表
    void increment() {
        // TODO: 自增 count_
    }
    int value() const {
        // TODO: 返回 count_
        return 0;  // 占位
    }
private:
    int count_;                   // 私有数据：外部不可直接访问
};
