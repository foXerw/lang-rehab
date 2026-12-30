# 动态内存 new/delete

## 学习目标
- 用 `new` / `delete` 在堆上分配与释放单个对象。
- 用 `new[]` / `delete[]` 分配与释放数组。
- 认识内存泄漏与配对错误，了解现代 C++ 的更优解（智能指针）。

## 精读

**堆 vs 栈**：栈对象随作用域自动回收；堆对象用 `new` 手动申请、`delete` 手动释放，生命期由你掌控。

```cpp
int* p = new int(42);   // 堆上分配，初值 42
// ... 使用 *p ...
delete p;               // 释放——之后不再用 p
```

**数组**：`new[]` 分配，必须用 `delete[]`（带方括号）释放。

```cpp
int* a = new int[3];    // 3 个 int
a[0] = 1; a[1] = 2; a[2] = 3;
delete[] a;             // 数组用 delete[]
```

**为什么要手动管理**：堆生命期灵活，但代价是"忘了释放就泄漏、配对错误就是未定义行为"。

## 常见坑
- **忘 `delete` → 内存泄漏**：`new` 出来的对象不释放，进程结束前一直占用。对策：用智能指针（下一 track 详谈）。
- **`new[]` 配 `delete`（无方括号）是 UB**：数组必须 `delete[]`，单对象必须 `delete`，不可混用。
- **现代 C++ 尽量别裸用 `new`/`delete`**：用 `std::unique_ptr`、`std::vector` 等，让资源随对象生命期自动管理（RAII）。

## 动手
打开 `exercise.cpp`，按 `// TODO` 补完 `make_int`（`new int(v)`）和 `make_array`（`new int[n]` 填充），然后：

```bash
python rehab.py run --lang cpp 10-memory-new-delete
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/memory)
- 本节引入标准：cpp98
- 上一节：const 与 constexpr
- 下一节：string 与 string_view
