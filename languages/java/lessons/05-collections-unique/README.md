# 保序去重

## 思路

LinkedHashSet 在去重的同时保留插入顺序。将结果复制为列表，隔开集合类型。

## 边界与练习

HashSet 不保证迭代顺序。试试字典序与输入顺序相反的名字。

## 延伸阅读

[Java 17 标准库](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/module-summary.html)
