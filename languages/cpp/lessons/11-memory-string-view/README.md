# string 与 string_view

## 学习目标
- 用 `std::string` 拥有并管理一段可变文本。
- 用 `std::string_view`（C++17）做**非拥有、只读**的字符串引用，避免拷贝。

## 精读

**std::string**：拥有字符数据、管理其生命期，可增删改。

```cpp
std::string s = "hello";
s += "!";            // 可变
std::cout << s;      // hello!
```

**std::string_view**：一个"指针 + 长度"的只读视图，**不拥有**数据、不管理生命期。从 `std::string`、字符串字面量都能隐式构造，传参时**零拷贝**。

```cpp
int count_char(std::string_view s, char c);   // 接受 string、字面量、string_view
count_char(std::string("banana"), 'a');       // OK
count_char("banana", 'a');                    // OK（字面量）
```

**为什么用 string_view 做只读形参**：比 `const std::string&` 更通用（能直接接字面量且不强制构造 string），比按值 `std::string` 更省（不拷贝）。

## 常见坑
- **`string_view` 指向临时量会悬空**：`std::string_view sv = std::string("tmp");` —— 临时 string 在语句末销毁，sv 悬空。**别让 string_view 活过它指向的对象。**
- **隐式转换的代价被误读**：从 `std::string` 构造 `string_view` 是 O(1)（只取指针+长度），但从 `const char*` 构造要 `strlen`（O(n)）。
- **不是所有接口都该用 string_view**：需要 owning 或修改时仍用 `std::string`。

## 动手
打开 `exercise.cpp`，按 `// TODO` 补完 `count_char`（range-for 数字符），然后：

```bash
python rehab.py run --lang cpp 11-memory-string-view
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/memory)
- 本节引入标准：cpp17
- 上一节：动态内存 new/delete
