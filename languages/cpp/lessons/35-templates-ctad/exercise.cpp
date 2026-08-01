// 动手练习：补完 get_second，让 test.cpp 通过。不要改 Pair。

template <typename A, typename B>
struct Pair {
    A first;
    B second;
    Pair(A a, B b) : first(a), second(b) {}
};

// 用 CTAD 构造 Pair(1, 2.5)（自动推导为 Pair<int,double>），返回其 second。
double get_second() {
    // TODO: Pair p(1, 2.5);   // CTAD：无需写 Pair<int,double>
    //       return p.second;
    return 0.0;   // 占位
}
