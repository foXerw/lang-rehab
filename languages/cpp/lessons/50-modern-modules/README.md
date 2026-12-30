# modules

## 学习目标
- 理解 C++20 **模块**（modules）：替代头文件 `#include` 的现代代码组织方式。
- 认识 `export module`、`import` 语法及其优势。

## 精读

**问题**：`#include` 把整个头文件文本展开——重复解析、编译慢、宏污染、顺序依赖。

**模块**：把代码编译成二进制接口（BMI），`import` 时直接加载——更快、更干净。

```cpp
// === math.ixx（模块接口文件）===
export module math;
export int square(int x) { return x * x; }    // export：对外可见
int helper() { return -1; }                     // 无 export：模块私有

// === main.cpp ===
import math;          // 导入模块（不是 #include！）
int main() {
    square(5);        // 25（export 的可见）
    // helper();      // 编译错误：未 export，不可见
}
```

**优势**：
- **编译更快**：模块接口只编译一次，`import` 直接加载 BMI。
- **无宏污染**：模块不泄漏宏（`#include` 会）。
- **封装更好**：只 `export` 的名字对外可见，其余是模块私有。
- **无顺序依赖**：不像头文件有包含顺序问题。

## 当前限制

> 本课用普通 C++ 编译演示（函数本身）；实际模块构建需 CMake 的 `FILE_SET CXX_MODULES` 或手动 MSVC `.ixx` 编译。语法概念完全一致。

## 常见坑
- **CMake 支持是实验性的**（CMake 3.28+ 有原生支持）；各编译器实现仍在演进。
- **模块与头文件混用**：迁移是渐进的；`import std;`（标准库模块）是新方向。
- **不能用 `#include` 模块**：`import` 是新的预处理机制，与 `#include` 不同。

## 动手
打开 `exercise.cpp`，按 `// TODO` 实现 `square`（这个函数就是模块里会 `export` 的内容），然后：

```bash
python rehab.py run --lang cpp 50-modern-modules
```

测试变绿即掌握（README 理解了模块语法与优势）。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/cpp23)
- 本节引入标准：cpp20
- 上一节：三路比较 <=>
- 下一节：用 concept/ranges/模块综合重写一例
