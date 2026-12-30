# struct 与聚合

## 学习目标
- 用 `struct` 把相关数据组合成一个自定义类型。
- 会聚合初始化、成员访问（`.`）、struct 的值语义（拷贝）。

## 精读

**定义与使用**：struct 把若干成员打包成一个类型。

```cpp
struct Point { int x; int y; };
Point p{3, 4};      // 聚合初始化（按成员顺序）
p.x                 // 3（成员访问）
```

**值语义**：struct 默认按值拷贝——赋值 / 传参得到独立副本。

```cpp
Point q = p;     // 拷贝
q.x = 99;        // 改 q 不影响 p
```

**传参**：只读用 `const T&`（避免拷贝、不能改）；要修改实参用 `T&`。

## 常见坑
- **未初始化成员**：局部 struct 变量的成员默认未初始化（读未定义行为）——声明就用 `{}` 聚合初始化。
- **struct vs class**：二者几乎一样，仅默认访问不同（struct 默认 public，class 默认 private）。纯粹放数据用 struct，要封装用 class。
- **按值拷贝的代价**：成员多/大时，传参用 `const T&` 避免拷贝。

## 动手
打开 `exercise.cpp`，按 `// TODO` 补完 `distance_sq`（两点距离平方），然后：

```bash
python rehab.py run --lang cpp 12-composite-struct
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/classes)
- 本节引入标准：cpp98
- 下一节：class、访问控制、构造/析构
