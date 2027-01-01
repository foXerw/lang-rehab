# 检查未知输入

## 思路

unknown 强制调用方先检查再使用。排除 null 后才可以用 in 判断是否存在属性。

## 边界与练习

类型谓词会影响后续推断，但编译器不会替你验证运行时条件。测试数字 id 和空字符串 id。

## 延伸阅读

[TypeScript 手册](https://www.typescriptlang.org/docs/handbook/intro.html)
