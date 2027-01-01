# 分阶段汇总管道数据

## 思路

begin 负责初始化，process 处理每个对象，end 只输出一次累计值。

## 边界与练习

中间结果若写到成功流里会导致结果多于一个。试试只传一个负数。

## 延伸阅读

[PowerShell 语言参考](https://learn.microsoft.com/zh-cn/powershell/module/microsoft.powershell.core/about/)
