# 转换成功分支

## 思路

两个泛型参数分别表示转换前后的成功值。错误分支不依赖这两个参数，收窄后可以直接返回。

## 边界与练习

用抛出异常的回调测试失败分支。成功值也可能是 0。

## 延伸阅读

[TypeScript 手册](https://www.typescriptlang.org/docs/handbook/intro.html)
