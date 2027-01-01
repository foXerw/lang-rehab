# 从 JSON 中提取字段

## 思路

将 JSON 反序列化为对象，再使用属性访问和管道筛选。布尔字段反序列化后可以直接判断。

## 边界与练习

空数组不应产生输出。检查禁用项目位于首位时的行为。

## 延伸阅读

[PowerShell 语言参考](https://learn.microsoft.com/zh-cn/powershell/module/microsoft.powershell.core/about/)
