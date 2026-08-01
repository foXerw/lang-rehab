// 完整可运行示例：照着读。
#include <iostream>

class BankAccount {
public:
    BankAccount() : balance_(0) {}
    void deposit(int amount) { balance_ += amount; }
    bool withdraw(int amount) {
        if (amount > balance_) return false;   // 不变式：余额不可为负
        balance_ -= amount;
        return true;
    }
    int balance() const { return balance_; }
private:
    int balance_;          // 私有：外部只能通过方法访问，从而守住不变式
};

int main() {
    BankAccount a;
    a.deposit(100);
    a.withdraw(30);
    std::cout << a.balance() << "\n";                       // 70
    std::cout << std::boolalpha << a.withdraw(1000) << "\n";// false（拒绝透支）
    std::cout << a.balance() << "\n";                       // 70（不变式保持）
    return 0;
}
