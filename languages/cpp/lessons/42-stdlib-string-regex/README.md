# string 与正则

## 学习目标
- 用 `<regex>` 做模式匹配（`regex_match`）、搜索（`regex_search`）、替换。
- 理解 ECMAScript 正则语法。

## 精读

**regex_match**：判断**整个串**是否匹配正则。

```cpp
#include <regex>

bool is_digits(const std::string& s) {
    return std::regex_match(s, std::regex("^[0-9]+$"));   // 全串数字
}
is_digits("123");   // true
is_digits("12a3");  // false
```

**regex_search**：在串中**搜索**匹配的子串（不要求全串匹配）。

```cpp
std::smatch m;
if (std::regex_search(text, m, std::regex("\\d{3}-\\d{4}"))) {
    m[0];    // 匹配到的子串
}
```

**regex_replace**：把匹配的部分替换。

```cpp
std::regex_replace(text, std::regex("\\d"), "#");   // 数字替换为 #
```

## 常见坑
- **regex 构造开销**：`std::regex` 编译模式有开销，高频调用时应预编译（存为 static/成员）。本课为教学直接构造。
- **C++ 正则默认 ECMAScript 语法**：`\d` 需在 C++ 字符串中写 `\\d`（转义反斜杠）。
- **`regex_match` 要求全串匹配**：与 `regex_search`（搜索子串）不同——只匹配前缀不算。

## 动手
打开 `exercise.cpp`，按 `// TODO` 用 `regex_match` 判断是否全数字，然后：

```bash
python rehab.py run --lang cpp 42-stdlib-string-regex
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/algorithm)
- 本节引入标准：cpp11
- 上一节：optional/variant/any/tuple
