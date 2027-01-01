# 按店铺汇总

## 思路

COUNT(*) 会计算组内所有行。SUM 忽略 NULL，如果全是 NULL 则需要单独填零。

## 边界与练习

比较 COUNT(amount) 和 COUNT(*)。为某家店添加退款负数，检查合计。

## 延伸阅读

[SQLite 查询语法](https://www.sqlite.org/lang_select.html)
