// 完整可运行示例：照着读。
#include <iostream>
#include <string>

template <typename A, typename B>
struct Pair {
    A first;
    B second;
    Pair(A a, B b) : first(a), second(b) {}
};

double get_second() {
    Pair p(1, 2.5);
    return p.second;
}

int main() {
    Pair p(1, 2.5);                 // CTAD：推导为 Pair<int,double>，无需写 <int,double>
    std::cout << p.first << " " << p.second << "\n";   // 1 2.5

    Pair q(std::string("x"), 3);    // 推导为 Pair<std::string,int>
    std::cout << q.first << " " << q.second << "\n";    // x 3
    return 0;
}
