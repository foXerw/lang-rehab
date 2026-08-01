// 完整可运行示例：照着读。
#include <iostream>

struct Point { int x; int y; };          // 把相关数据组合在一起

int distance_sq(const Point& a, const Point& b) {
    int dx = a.x - b.x;
    int dy = a.y - b.y;
    return dx * dx + dy * dy;
}

int main() {
    Point p{3, 4};                       // 聚合初始化
    Point q = {0, 0};                    // 等价写法
    std::cout << distance_sq(p, q) << "\n";     // 25
    std::cout << p.x << " " << p.y << "\n";     // 3 4（用 . 访问成员）

    Point r = p;                         // struct 是值类型：拷贝
    r.x = 99;
    std::cout << p.x << "\n";            // 3（p 不受 r 改动影响）
    return 0;
}
