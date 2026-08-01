// 动手练习：补完 square，让 test.cpp 通过。不要改签名。
//
// 概念说明（README 详述）：这个函数如果放在 C++20 模块里会写成：
//   // math.ixx
//   export module math;
//   export int square(int x) { return x * x; }
//
// 然后在另一个文件里：
//   import math;
//   int y = square(5);   // 25
//
// 本课用普通编译演示函数本身（模块构建需 CMake 模块支持）。

int square(int x) {
    // TODO: 返回 x * x
    return 0;   // 占位
}
