# 特化与偏特化

## 学习目标
- 用**全特化**为某个具体类型定制模板行为。
- 区分全特化与偏特化；知道函数模板不能偏特化。

## 精读

**全特化**：把模板的所有参数都固定到一个具体类型，提供专属实现。

```cpp
template <typename T>
struct TypeName { static std::string name() { return "generic"; } };   // 主模板

template <>
struct TypeName<int> { static std::string name() { return "int"; } };  // int 全特化

TypeName<int>::name();    // "int"（走特化）
TypeName<char>::name();   // "generic"（无特化，走主模板）
```

**偏特化**（类模板）：只固定部分参数或加约束。

```cpp
template <typename T>
struct TypeName<T*> { static std::string name() { return "pointer"; } };  // 对所有指针偏特化
```

## 常见坑
- **函数模板不能偏特化**：只能重载或全特化；要"部分定制"用类模板偏特化或 `if constexpr`/concepts。
- **特化签名须匹配主模板**：全特化的参数列表要与主模板对应，否则不算特化。
- **特化不自动共享接口**：特化是一个全新的类，可以有不同的成员（但通常应保持接口一致，避免意外）。

## 动手
打开 `exercise.cpp`，按 `// TODO` 让 `int`/`double` 的全特化 `name()` 返回对应字符串，然后：

```bash
python rehab.py run --lang cpp 33-templates-specialization
```

测试变绿即掌握（特化类型走特化、未特化类型走主模板）。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/language/templates)
- 本节引入标准：cpp98
- 上一节：类模板
- 下一节：可变参数模板
