# 读取哈希表配置

## 思路

用 ContainsKey 判断成员是否存在，然后再按键索引。判断值的真假会丢掉一些有效配置。

## 边界与练习

向表中加入以 null 为值的键，观察它与缺少键的区别。

## 延伸阅读

[PowerShell 语言参考](https://learn.microsoft.com/zh-cn/powershell/module/microsoft.powershell.core/about/)
