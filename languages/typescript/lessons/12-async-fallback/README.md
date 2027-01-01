# 捕获异步失败

## 思路

在 try 内等待 Promise，让拒绝进入当前 catch。直接返回 Promise 会让拒绝发生在离开 try 之后。

## 边界与练习

成功值可能是零。试着使用 Promise.reject 比较 return 和 return await 的行为。

## 延伸阅读

[TypeScript 手册](https://www.typescriptlang.org/docs/handbook/intro.html)
