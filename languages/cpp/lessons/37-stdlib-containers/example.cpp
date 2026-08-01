// 完整可运行示例：照着读。
#include <iostream>
#include <vector>
#include <map>
#include <string>

int sum_vector(const std::vector<int>& v) {
    int s = 0;
    for (int x : v) s += x;     // range-for 遍历
    return s;
}

int main() {
    std::vector<int> v = {1, 2, 3, 4};
    v.push_back(5);                      // 尾部添加
    std::cout << sum_vector(v) << "\n";  // 15
    std::cout << v.size() << "\n";       // 5

    std::map<std::string, int> ages = {{"Ada", 36}, {"Linus", 54}};
    ages["Grace"] = 85;                  // map：[] 插入/修改
    for (const auto& [name, age] : ages) {
        std::cout << name << ":" << age << " ";
    }
    std::cout << "\n";
    return 0;
}
