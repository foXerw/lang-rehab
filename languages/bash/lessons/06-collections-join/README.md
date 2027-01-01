# 连接任意个参数

## 思路

先保存分隔符再 shift。双引号内的 $* 使用 IFS 的首字符连接参数。

## 边界与练习

把 IFS 设为局部变量，避免改变调用方的拆词规则。测试中间和末尾的空值。

## 延伸阅读

[Bash 使用手册](https://www.gnu.org/software/bash/manual/bash.html)
