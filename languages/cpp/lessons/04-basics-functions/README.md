# 函数、参数传递、默认参数

## 学习目标
- 会定义函数、写返回类型，理解**声明**（原型）与**定义**的区别。
- 区分**值传递**（拷贝，不改原对象）与**引用传递**（可改原对象）。
- 会用**默认实参**，知道它只写在声明处一次。
- 理解**重载**：同名函数靠参数列表区分。

## 精读
函数把一段逻辑命名、参数化、可复用。声明给编译器看签名，定义给链接器看实现：
```cpp
int add(int a, int b);          // 声明（原型）
int add(int a, int b) {         // 定义
    return a + b;
}
```

**值传递**形参是实参的副本，函数内怎么改都不影响调用方：
```cpp
void inc_copy(int x) { ++x; }   // 改的是副本
int n = 1;
inc_copy(n);                    // n 仍是 1
```

**引用传递**用 `T&` 形参直接绑定调用方的变量，可修改原对象：
```cpp
void triple(int& x) { x *= 3; }
int v = 4;
triple(v);                      // v 变成 12
```
只想避免拷贝、不改值时，用 `const T&`（尤其对 `std::string`、容器等大对象）。

**默认实参**让调用方可省略尾部参数；它**只在声明处写一次**（有定义就写在定义的声明位置）：
```cpp
std::string greet(const std::string& name, const std::string& greeting = "Hello") {
    return greeting + ", " + name;
}
greet("Ada");            // "Hello, Ada"
greet("Ada", "Hi");      // "Hi, Ada"
```

**重载**让同名函数靠参数列表区分，编译器按实参类型选最佳匹配：
```cpp
void show(int x);
void show(const std::string& s);
show(42);     // 调 int 版
show("hi");   // 调 string 版
```

## 常见坑
- **按值传递不修改原对象**：写了 `void inc(int x)` 还指望改调用方，是经典错觉——要改原对象用 `int&`。
- **临时量不能绑非 const 引用**：`triple(5)` 编译失败，字面量 `5` 是右值；非 const 引用只能绑定到变量。
- **默认参数只在声明处写一次**：声明和定义同时给默认值会重定义报错；通常只写在声明（头文件）里。
- **重载二义性**：`void f(long)` 与 `void f(double)`，调用 `f(1)`（int）时两者都要转换，编译器无法择优，报歧义错误。

## 动手
打开 `exercise.cpp`，按 `// TODO` 补完 `add` / `triple` / `greet` 三个函数（不要改签名，含默认参数），然后：
```bash
python rehab.py run --lang cpp 04-basics-functions
```
通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/basic)
- 本节引入标准：cpp98
- 上一节：控制流 if/for/while/range-for
- 下一节：作用域与生命周期
