# 多字段比较器

## 思路

比较器的 reversed 只应应用于需要倒序的比较阶段。用 thenComparing 再追加同分规则。

## 边界与练习

把 reversed 放在最后会同时反转名字顺序。避免通过整数相减比较分数。

## 延伸阅读

[Java 17 标准库](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/module-summary.html)
