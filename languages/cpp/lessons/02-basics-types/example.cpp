// 完整可运行示例：照着读。
#include <iostream>

int add(int a, int b) {
    return a + b;
}

int main() {
    auto x = add(2, 3);          // auto 推导为 int
    std::cout << "2 + 3 = " << x << "\n";
    return 0;
}
