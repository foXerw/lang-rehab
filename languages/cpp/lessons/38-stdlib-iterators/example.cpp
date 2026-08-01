// 完整可运行示例：照着读。
#include <iostream>
#include <vector>

template <typename Iter, typename T>
int count_eq(Iter first, Iter last, const T& value) {
    int n = 0;
    for (auto it = first; it != last; ++it)   // 经典迭代器循环
        if (*it == value) ++n;
    return n;
}

int main() {
    std::vector<int> v = {1, 2, 3, 2, 2};
    std::cout << count_eq(v.begin(), v.end(), 2) << "\n";   // 3

    // range-for 的底层就是迭代器：for(auto it=v.begin(); it!=v.end(); ++it)
    for (int x : v) std::cout << x << " ";
    std::cout << "\n";
    return 0;
}
