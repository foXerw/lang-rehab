# 错误处理

## 学习目标
用 try/catch。

## 精读

先尝试练习，再对照参考实现（`example.js`）检查自己的写法。

```js
function divide(a, b) {
    // Number 除零不会自动抛出异常，需显式检查。
    if (b === 0) throw new RangeError("denominator is zero");
    return a / b;
}

function safeDivide(a, b) {
    try {
        return divide(a, b);
    } catch (error) {
        if (error instanceof RangeError) return null;
        throw error;
    }
}
module.exports = { safeDivide };
```

本节对应 JavaScript 版本：`es2015`。理解上述代码后，在 `exercise.js` 中按 `TODO` 提示实现相同功能。

## 常见坑

- 对照断言检查返回值和类型。再试一个用例没有覆盖的输入。
- 仔细看 `TODO` 注释的提示，不要改函数签名。
- 如果测试报错，先看错误信息定位问题，再修改 `exercise`。

## 动手

打开 `exercise.js`，按 `TODO` 补完代码，然后：

```bash
python rehab.py run --lang javascript 40-eng-errors
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [JavaScript 官方文档](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
- 本节引入版本：es2015