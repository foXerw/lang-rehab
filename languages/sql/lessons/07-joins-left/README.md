# 保留零订单用户

## 思路

用左连接保留左表所有行。将支付条件放到 ON 中，再统计订单 id 的个数。

## 边界与练习

放到 WHERE 会过滤掉空匹配。试试两位同名用户，注意分组键。

## 延伸阅读

[SQLite 查询语法](https://www.sqlite.org/lang_select.html)
