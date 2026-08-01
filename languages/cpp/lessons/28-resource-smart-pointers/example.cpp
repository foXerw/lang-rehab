// 完整可运行示例：照着读。
#include <iostream>
#include <memory>

std::unique_ptr<int> make_owner(int v) { return std::make_unique<int>(v); }

int main() {
    // unique_ptr：独占所有权，不可拷贝、可移动；出作用域自动 delete。
    auto p = make_owner(42);
    std::cout << *p << "\n";             // 42

    // shared_ptr：共享所有权（引用计数），最后一个引用消失才删除。
    auto sp = std::make_shared<int>(7);
    auto sp2 = sp;                        // 拷贝：计数 2
    std::cout << *sp << " " << *sp2 << "\n";   // 7 7

    // weak_ptr：观察 shared_ptr 但不增加计数，用来打破循环引用。
    std::weak_ptr<int> wp = sp;
    if (auto locked = wp.lock()) {        // 提升为 shared_ptr 检查是否还活着
        std::cout << *locked << "\n";     // 7
    }
    return 0;
}   // p、sp、sp2 离开作用域：资源自动释放
