// 完整可运行示例：照着读。
#include <iostream>
#include <vector>
#include <algorithm>

int max_in(const std::vector<int>& v) {
    if (v.empty()) return 0;
    return *std::max_element(v.begin(), v.end());   // max_element 返回迭代器，解引用取值
}

int main() {
    std::vector<int> v = {3, 1, 4, 1, 5};
    std::cout << max_in(v) << "\n";          // 5

    std::sort(v.begin(), v.end());           // 排序（原地）
    for (int x : v) std::cout << x << " ";   // 1 1 3 4 5
    std::cout << "\n";

    auto it = std::find(v.begin(), v.end(), 3);   // 查找
    if (it != v.end()) std::cout << "found\n";
    return 0;
}
