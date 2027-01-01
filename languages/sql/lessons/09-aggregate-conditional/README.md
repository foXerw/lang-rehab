# 条件聚合

## 思路

让每一行先根据条件映射到 0 或 1，再对同一组内的标记求和。

## 边界与练习

如果省掉 ELSE 0，完全没有正金额的组可能返回 NULL。

## 延伸阅读

[SQLite 查询语法](https://www.sqlite.org/lang_select.html)
