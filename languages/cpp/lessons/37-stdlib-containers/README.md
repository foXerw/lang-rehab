# 容器总览 (vector/map/unordered_map)

## 学习目标
- 会用 `std::vector`（动态数组）、`std::map`（有序键值）等 STL 容器。
- 会增删查、遍历、取大小。

## 精读

**vector**：连续存储的动态数组，按下标随机访问 O(1)，尾部增删均摊 O(1)。

```cpp
std::vector<int> v = {1, 2, 3};
v.push_back(4);     // 尾部添加
v.size();           // 4
v[0];               // 1
for (int x : v) { /* ... */ }   // range-for 遍历
```

**map / unordered_map**：键值对。`map` 有序（红黑树，O(log n)）；`unordered_map` 哈希（平均 O(1)）。

```cpp
std::map<std::string, int> m;
m["a"] = 1;         // 不存在则插入
m.at("a");          // 访问（越界抛异常，比 [] 安全）
for (const auto& [k, v] : m) { /* ... */ }
```

## 常见坑
- **`[]` 越界是 UB**：`v[100]` 超范围未定义；要边界检查用 `v.at(100)`（抛异常）。
- **`map[]` 会插入**：`m[key]` 当 key 不存在时会插入默认值——只想查就用 `find`/`contains`（C++20）。
- **迭代器失效**：vector 扩容后旧的迭代器/指针/引用失效；扩容后别再用旧迭代器。

## 动手
打开 `exercise.cpp`，按 `// TODO` 遍历 `std::vector` 求和，然后：

```bash
python rehab.py run --lang cpp 37-stdlib-containers
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/algorithm)
- 本节引入标准：cpp98
- 下一节：迭代器
