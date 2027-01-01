# 筛选活跃店铺

## 思路

WHERE 发生在分组前，HAVING 根据组内统计量决定是否保留该组。

## 边界与练习

先过滤再计数，退款和零元订单都不应让店铺达标。

## 延伸阅读

[SQLite 查询语法](https://www.sqlite.org/lang_select.html)
