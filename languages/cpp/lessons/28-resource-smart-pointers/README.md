# unique_ptr / shared_ptr / weak_ptr

## 学习目标
- 用智能指针（RAII）自动管理堆对象，告别裸 `new`/`delete`。
- 区分 `unique_ptr`（独占）、`shared_ptr`（共享计数）、`weak_ptr`（不占计数）。

## 精读

**`std::unique_ptr`**：独占所有权——不可拷贝、可移动。出作用域自动 `delete`。

```cpp
std::unique_ptr<int> p = std::make_unique<int>(42);
*p;            // 42
// 出作用域 → 自动 delete，无泄漏
```

优先用 `std::make_unique`（异常安全、避免裸 `new`）。

**`std::shared_ptr`**：共享所有权，带引用计数；拷贝 +1、析构 -1，归 0 才删除。

```cpp
auto sp = std::make_shared<int>(7);
auto sp2 = sp;     // 计数 2
```

**`std::weak_ptr`**：观察 `shared_ptr` 但**不**增加计数；用 `lock()` 提升检查对象是否仍存活。用来打破 `shared_ptr` 循环引用。

## 常见坑
- **`shared_ptr` 循环引用**：两个对象互相 `shared_ptr` 对方 → 计数永不归 0 → 内存泄漏。用 `weak_ptr` 打破环。
- **`unique_ptr` 不可拷贝**：只能移动（`std::move`）。想转移所有权时移动它。
- **优先 `make_unique`/`make_shared`**：比裸 `new` 更异常安全、有时更省（`shared_ptr` 一次分配）。

## 动手
打开 `exercise.cpp`，按 `// TODO` 用 `std::make_unique<int>(v)` 返回，然后：

```bash
python rehab.py run --lang cpp 28-resource-smart-pointers
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/memory)
- 本节引入标准：cpp11
- 上一节：完美转发 std::forward
- 下一节：异常与异常安全等级
