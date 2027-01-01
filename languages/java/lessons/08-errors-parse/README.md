# 处理数字格式错误

## 思路

parseInt 在输入无效和越界时抛出 NumberFormatException。只捕获预期的异常。

## 边界与练习

留意合法的零，不能用零代表错误。试试最大 int 再加一。

## 延伸阅读

[Java 17 标准库](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/module-summary.html)
