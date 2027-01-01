# 查找从未下单的人

## 思路

相关子查询对当前用户寻找匹配行。NOT EXISTS 在没有匹配行时成立。

## 边界与练习

NOT IN 的列表里有 NULL 时可能得不到预期结果。对照第二组数据推演。

## 延伸阅读

[SQLite 查询语法](https://www.sqlite.org/lang_select.html)
