# 用记录表示价格

## 思路

记录组件有同名访问器。参与乘法的一个操作数要提前提升到 long。

## 边界与练习

结果赋给 long 之前，两个 int 相乘可能已经溢出。测试 5 万乘 5 万。

## 延伸阅读

[Java 17 标准库](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/module-summary.html)
