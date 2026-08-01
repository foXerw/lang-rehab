// 动手练习：补完成员函数，让 test.cpp 通过。不要改类定义的其余部分。

class BankAccount {
public:
    BankAccount() : balance_(0) {}
    void deposit(int amount) {
        // TODO: 余额增加 amount
    }
    bool withdraw(int amount) {
        // TODO: 若 amount > 余额，则不改并返回 false；否则扣款、返回 true
        return false;  // 占位
    }
    int balance() const {
        // TODO: 返回当前余额
        return 0;  // 占位
    }
private:
    int balance_;   // 私有：外部只能通过上面的方法间接操作
};
