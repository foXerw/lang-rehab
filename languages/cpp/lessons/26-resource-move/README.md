# 右值引用与移动语义

## 学习目标
- 用**移动构造**窃取资源（指针交接），避免昂贵的深拷贝。
- 理解右值引用 `T&&` 与 `std::move`；移动后源对象的状态。

## 精读

**问题**：按值拷贝一个持有堆数据的对象要复制整块内存——昂贵。**移动**则把资源的所有权"搬家"：拷贝指针、清空源。

```cpp
class Buffer {
public:
    explicit Buffer(int n) : data_(new int[n]), size_(n) {}
    ~Buffer() { delete[] data_; }
    Buffer(Buffer&& o) noexcept : data_(nullptr), size_(0) {
        data_ = o.data_;   size_ = o.size_;   // 偷指针
        o.data_ = nullptr; o.size_ = 0;       // 源置空
    }
    int size() const { return size_; }
private:
    int* data_;
    int  size_;
};

Buffer a(10);
Buffer b(std::move(a));    // 移动而非拷贝：a 的数据归 b，a 被清空
```

**`std::move`**：本质是把左值**强制转换**成右值引用，从而匹配移动构造/赋值——它本身不"移动"任何东西。

**移动后源对象**：处于"有效但未指定"状态（可析构、可重新赋值，但值未知）。本课约定为空。

## 常见坑
- **`std::move` 不移动**：它只是 cast；真正"搬"是移动构造/赋值在做。
- **移动后还用源对象**：源处于未指定状态，别读它的值（除了重新赋值/析构）。
- **移动操作要 `noexcept`**：`std::vector` 等容器在扩容时，只有 `noexcept` 移动 ctor 才会被选用（否则退化成拷贝以保证强异常安全）。

## 动手
打开 `exercise.cpp`，按 `// TODO` 在移动构造里窃取 `o` 的 `data_`/`size_` 并置空 `o`，然后：

```bash
python rehab.py run --lang cpp 26-resource-move
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/memory)
- 本节引入标准：cpp11
- 上一节：RAII
- 下一节：完美转发 std::forward
