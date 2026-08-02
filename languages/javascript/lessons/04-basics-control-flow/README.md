# 控制流

## 学习目标
用 if/for 控制流程。

## 精读

以下是本节的参考实现（`example.js`），仔细阅读注释和代码结构：

```js
function fizzbuzz(n) {
    if(n%15===0) return "FizzBuzz";
    if(n%3===0) return "Fizz";
    if(n%5===0) return "Buzz";
    return String(n);
}
module.exports = { fizzbuzz };
```

本节对应 JavaScript 版本：`es2015`。理解上述代码后，在 `exercise.js` 中按 `TODO` 提示实现相同功能。

## 常见坑

- 注意 `test` 文件中的**边界断言**——空输入、零值、负数、单元素等情况。
- 仔细看 `TODO` 注释的提示，不要改函数签名。
- 如果测试报错，先看错误信息定位问题，再修改 `exercise`。

## 动手

打开 `exercise.js`，按 `TODO` 补完代码，然后：

```bash
track run --lang javascript 04-basics-control-flow
```

测试变绿即掌握。

## 延伸阅读
- [JavaScript 官方文档](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
- 本节引入版本：es2015