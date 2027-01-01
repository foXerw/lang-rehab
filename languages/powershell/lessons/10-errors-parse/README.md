# 用引用接收解析结果

## 思路

TryParse 同时返回成功标记并写入引用参数。先声明变量，再用 ref 传入。

## 边界与练习

独立调用 TryParse 会额外输出布尔值。把调用结果放在条件里。

## 延伸阅读

[PowerShell 语言参考](https://learn.microsoft.com/zh-cn/powershell/module/microsoft.powershell.core/about/)
