# 筛选管道中的数值

## 思路

管道逐个传递对象，Where-Object 的脚本块决定当前对象能否继续通过。

## 边界与练习

测试端用数组子表达式收集输出，这样只有一个结果时也保持数组形状。

## 延伸阅读

[PowerShell 语言参考](https://learn.microsoft.com/zh-cn/powershell/module/microsoft.powershell.core/about/)
