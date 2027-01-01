# 收窄联合类型

## 思路

typeof 作为条件能在分支内收窄联合类型。调用字符串方法之前要排除数字。

## 边界与练习

空白字符串应返回空串。比较 0 与字符串 00。

## 延伸阅读

[TypeScript 手册](https://www.typescriptlang.org/docs/handbook/intro.html)
