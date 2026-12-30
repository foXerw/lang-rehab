# 函数指针与 std::function

## 学习目标
- 用**函数指针**把"函数本身"当参数/变量传递。
- 用 `std::function` 做更通用的可调用对象包装。

## 精读

**函数指针**：指向某个函数的指针，可调用。

```cpp
int dbl(int x) { return x * 2; }
int (*fp)(int) = dbl;     // fp 指向 dbl
fp(21);                   // 42（通过指针调用）
```

**作参数（回调）**：把"对每个元素做什么"作为函数指针传进去。

```cpp
int apply(int (*f)(int), int x) { return f(x); }
apply(dbl, 21);           // 42（函数名 dbl 自动退化为指针）
```

**std::function**：能装函数指针、lambda、仿函数等的通用包装，语法干净，但有一次类型擦除的运行时开销。

```cpp
std::function<int(int)> g = dbl;
g(21);                    // 42
```

## 常见坑
- **语法啰嗦**：`int (*f)(int)` 难读；用 `using BinOp = int(*)(int);` 起别名，或直接用 `std::function<int(int)>`。
- **调用空函数指针/std::function 是 UB/异常**：调用前确认非空（std::function 空调用抛 `std::bad_function_call`）。
- **函数指针 vs 成员函数指针**：成员函数指针语法不同（`&Class::method`），别混淆。

## 动手
打开 `exercise.cpp`，按 `// TODO` 补完 `apply`（通过函数指针调用并返回结果），然后：

```bash
python rehab.py run --lang cpp 17-funcs-function-pointers
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/functions)
- 本节引入标准：cpp98
- 上一节：重载与 name lookup
- 下一节：lambda 表达式
