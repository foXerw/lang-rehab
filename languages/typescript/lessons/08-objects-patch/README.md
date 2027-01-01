# 局部更新配置

## 思路

Partial 将顶层字段变成可选。对象展开时后出现的同名属性会覆盖前面的值。

## 边界与练习

展开是浅复制。可以冻结原对象来发现误写。

## 延伸阅读

[TypeScript 手册](https://www.typescriptlang.org/docs/handbook/intro.html)
