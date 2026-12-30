# 完美转发 std::forward

## 学习目标
- 用**万能引用** `T&&`（模板推导时）接收任意实参。
- 用 `std::forward<T>` 保持实参的**值类别**（左值/右值）转发给下一层。

## 精读

**问题**：一个转发函数要把实参原样传给 `target`。若直接传 `arg`，它有名字、是左值——右值实参也会被当成左值，匹配错误的重载。

**万能引用**：在模板里 `T&&` 经推导可绑左值（`T= int&`）或右值（`T=int`）——这叫万能引用（不是普通右值引用）。

**std::forward**：条件转换——实参原本是右值就转回右值，是左值就保持左值。

```cpp
int target(const int&);   // 左值版
int target(int&&);        // 右值版

template <typename T>
int forward_to_target(T&& arg) {
    return target(std::forward<T>(arg));   // 保持值类别
}

int x = 5;
forward_to_target(x);     // 左值 → target(const int&)
forward_to_target(42);    // 右值 → target(int&&)
```

## 常见坑
- **`T&&` 在模板里才是万能引用**：非模板的 `int&&` 就是普通右值引用；只有"模板参数 `T` 的 `T&&`"且经推导才是万能引用。
- **`std::forward` vs `std::move`**：`std::move` 无条件转右值；`std::forward<T>` 条件转换（保持原类别）。转发用 forward，明确搬运用 move。
- **忘了 `T` 模板参数**：`std::forward<T>(arg)` 必须带 `T`，否则无法判断原类别。

## 动手
打开 `exercise.cpp`，按 `// TODO` 用 `std::forward<T>(arg)` 转发，然后：

```bash
python rehab.py run --lang cpp 27-resource-perfect-forwarding
```

测试变绿即掌握（左值实参转发到左值重载、右值实参到右值重载）。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/memory)
- 本节引入标准：cpp11
- 上一节：右值引用与移动语义
- 下一节：unique_ptr / shared_ptr / weak_ptr
