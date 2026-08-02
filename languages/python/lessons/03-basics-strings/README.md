# 字符串与切片

## 学习目标
- 掌握字符串切片 `[start:stop:step]`。
- 用 f-string 格式化。
- 用常用方法（upper/lower/split/join/strip/replace）。

## 精读

**切片**：`s[::-1]` 反转、`s[1:4]` 取子串、`s[:3]` 前三个。

**f-string**：`f"Hello, {name}!"`。

**常用方法**：`.upper()` / `.lower()` / `.split(",")` / `",".join([...])` / `.strip()` / `.replace("a","b")`。

## 常见坑
- **字符串不可变**：`s.upper()` 返回新字符串，不改原 s。
- **split 空串**：`"".split()` 返回 `[]`，但 `"".split(" ")` 返回 `[""]`。

## 动手
补完 `reverse_string`（用切片 `[::-1]`）和 `shout`（用 `.upper() + "!"`），然后 `track run --lang python 03-basics-strings`。

## 延伸阅读
- [Python 官方文档](https://docs.python.org/3/tutorial/)
- 本节引入标准：py3.6
- 上一节：变量与基本类型（）
- 下一节：控制流 if/for/while（）
