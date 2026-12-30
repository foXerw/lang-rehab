# 泛型 lambda

## 学习目标
- 用**泛型 lambda**（`auto` 参数，C++14）写一份"对多种类型通用"的闭包。

## 精读

**普通 lambda** 的参数类型固定；**泛型 lambda** 用 `auto` 参数，相当于编译器为每个调用生成一份对应的 `operator()`（模板）。

```cpp
auto add = [](auto a, auto b) { return a + b; };
add(2, 3);                 // 5   —— int 实例化
add(1.5, 2.5);             // 4   —— double 实例化
add(std::string("x"), std::string("y"));   // "xy" —— string 实例化
```

一份代码、多种类型：只要该类型支持 `+`，就能用。

**配合标准库**：泛型 lambda 特别适合做 `<algorithm>` 的谓词，对不同元素类型通用。

## 常见坑
- **不是真正的"任意类型"**：类型必须支持 lambda 体里的操作（如 `+`），否则对该类型编译失败。
- **`std::function` 会擦除类型**：把泛型 lambda 装进 `std::function<T>` 时须固定签名，丢掉了"对任意类型通用"的多态——需要多态时直接用 `auto` 持有 lambda。
- **与函数模板的关系**：泛型 lambda 本质是编译器生成的、带模板 `operator()` 的闭包类。

## 动手
打开 `exercise.cpp`，按 `// TODO` 让 `make_adder()` 返回 `[](auto a, auto b){ return a + b; }`，然后：

```bash
python rehab.py run --lang cpp 19-funcs-generic-lambda
```

测试变绿即掌握（测试对同一闭包传 int / double / std::string 三种类型）。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/functions)
- 本节引入标准：cpp14
- 上一节：lambda 表达式
