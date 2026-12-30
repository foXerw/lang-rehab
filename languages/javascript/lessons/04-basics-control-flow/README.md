# 控制流

## 学习目标
用 if/for 控制流程。

## 精读

先尝试练习，再对照参考实现（`example.js`）检查自己的写法。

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

- 对照断言检查返回值和类型。再试一个用例没有覆盖的输入。
- 仔细看 `TODO` 注释的提示，不要改函数签名。
- 如果测试报错，先看错误信息定位问题，再修改 `exercise`。

## 动手

打开 `exercise.js`，按 `TODO` 补完代码，然后：

```bash
python rehab.py run --lang javascript 04-basics-control-flow
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [JavaScript 官方文档](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
- 本节引入版本：es2015