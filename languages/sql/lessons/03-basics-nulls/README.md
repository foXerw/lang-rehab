# 缺失值与空字符串

## 思路

COALESCE 取第一个非 NULL 的表达式。空字符串本身也是有效值。

## 边界与练习

用等号与 NULL 比较会得到未知。试着用 CASE 和 IS NULL 改写。

## 延伸阅读

[SQLite 查询语法](https://www.sqlite.org/lang_select.html)
