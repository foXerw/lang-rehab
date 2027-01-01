# 限制传感器读数

## 思路

先分别处理上下界，再返回区间内的原值。相等时保留边界本身。

## 边界与练习

C 中不能连写 lo <= x <= hi。把上下界设成同一个负数再试。

## 延伸阅读

[C 语言参考手册](https://en.cppreference.com/w/c/language.html)
