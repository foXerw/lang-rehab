// 完整可运行示例：照着读。
#include <iostream>
#include <stdexcept>

int double_or_throw(int n) {
    if (n < 0) throw std::invalid_argument("n must be non-negative");
    return n * 2;
}

int main() {
    try {
        std::cout << double_or_throw(5) << "\n";    // 10
        std::cout << double_or_throw(-1) << "\n";   // 抛出
    } catch (const std::invalid_argument& e) {
        std::cout << "caught: " << e.what() << "\n"; // caught: n must be non-negative
    }
    return 0;
}
