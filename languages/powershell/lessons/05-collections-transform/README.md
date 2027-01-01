# 规范化名称列表

## 思路

可以先用 ForEach-Object 转换，再用 Where-Object 筛选。ToLowerInvariant 让结果不受当前区域影响。

## 边界与练习

含空格的名字需要保留内部空格。检查全空白输入不会输出占位字符串。

## 延伸阅读

[PowerShell 语言参考](https://learn.microsoft.com/zh-cn/powershell/module/microsoft.powershell.core/about/)
