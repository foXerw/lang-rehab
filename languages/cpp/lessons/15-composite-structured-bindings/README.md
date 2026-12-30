# 结构化绑定

## 学习目标
- 用结构化绑定（C++17）**一次解构** struct / pair / tuple / 数组到多个变量。

## 精读

**解构 struct**：按声明顺序把成员绑到各变量。

```cpp
struct Result { int code; std::string msg; };
Result r = make_result(42);
auto [code, msg] = r;     // code==42, msg=="ok"
```

**解构数组 / pair / tuple**：同样按顺序绑定。

```cpp
int arr[2] = {7, 8};
auto [a, b] = arr;        // a==7, b==8

std::pair p = {1, 2.0};
auto [i, d] = p;          // i==1, d==2.0
```

**`auto&` 引用绑定**：默认是拷贝；想引用原对象用 `auto&`（`auto& [x, y] = point;`）。

## 常见坑
- **绑定数量必须匹配**：struct 有几个成员、数组有几个元素，就得给几个变量，否则编译错误。
- **默认拷贝**：`auto [x, y] = p;` 绑定的是 p 的**副本**；改 x 不影响 p。要改原对象用 `auto&`。
- **绑定到的类型是成员类型**：`auto` 推导出每个成员的类型；想统一控制用 `auto&` / `const auto&`。

## 动手
打开 `exercise.cpp`，按 `// TODO` 补完 `make_result`（按 code 正负返回不同 Result），然后：

```bash
python rehab.py run --lang cpp 15-composite-structured-bindings
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。（测试本身演示了结构化绑定：`auto [code, msg] = make_result(42);`。）

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/classes)
- 本节引入标准：cpp17
- 上一节：enum / enum class
