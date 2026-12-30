# 异常与异常安全等级

## 学习目标
- 用 `throw` 抛出、`try`/`catch` 捕获异常。
- 理解异常安全等级，以及为何 RAII 是异常安全的基石。

## 精读

**抛出与捕获**：

```cpp
int double_or_throw(int n) {
    if (n < 0) throw std::invalid_argument("n must be non-negative");
    return n * 2;
}

try {
    double_or_throw(-1);
} catch (const std::invalid_argument& e) {
    e.what();    // 错误描述
}
```

**按引用/const 捕获**：`catch (const std::exception& e)` 按基类引用捕获，能接到所有派生异常，且不切片。catch 顺序从具体到一般。

**异常安全等级**（从弱到强）：
- 基本：不泄漏资源、不变式不被破坏。
- 强（commit-or-rollback）：要么成功、要么状态如初。
- 不抛（`noexcept`）：绝不抛。

**RAII 让异常安全变自然**：栈展开时局部对象的析构**保证**调用，所以用 RAII 类型持有资源（智能指针、锁守卫）就能在异常下不泄漏。

## 常见坑
- **析构/移动不应抛异常**：栈展开期间抛异常会终止程序。dtor 默认 `noexcept`；移动操作也应 `noexcept`。
- **catch 顺序**：先具体后一般，否则编译器报错（基类在前会遮蔽派生）。
- **别用异常做正常控制流**：异常用于"异常"情况，正常路径走返回值/optional。

## 动手
打开 `exercise.cpp`，按 `// TODO` 让 `double_or_throw` 在 `n<0` 时抛 `std::invalid_argument`，然后：

```bash
python rehab.py run --lang cpp 29-resource-exceptions
```

测试变绿即掌握（doctest 用 `CHECK_THROWS_AS` 验证抛出）。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/memory)
- 本节引入标准：cpp98
- 上一节：unique_ptr / shared_ptr / weak_ptr
- 下一节：三/五/零法则
