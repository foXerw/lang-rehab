// 动手练习：补完 ctor/dtor，让 test.cpp 通过。不要改其余部分。

class Tracker {
public:
    Tracker() {
        // TODO: ++live_;   —— 构造即"获取资源"
    }
    ~Tracker() {
        // TODO: --live_;   —— 析构即"释放资源"
    }
    static int live() { return live_; }
private:
    static int live_;
};
int Tracker::live_ = 0;   // 静态成员定义
